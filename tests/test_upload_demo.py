"""Offline checks for the real-paper experiment, without downloading the article."""

import unittest
from unittest.mock import patch

from demo import check_upload as demo


class UploadDemoTests(unittest.TestCase):
    def test_direct_control_does_not_log_private_reasoning_or_partial_data(self):
        with (
            patch.object(demo.models, "THINK", True),
            patch.object(
                demo.models,
                "request",
                return_value={"message": {"thinking": "private", "content": "final"}},
            ) as send,
        ):
            self.assertEqual(demo.direct("gemma4:12b", "question"), "final")
            self.assertTrue(send.call_args.args[1]["think"])
            send.return_value["done_reason"] = "length"
            with self.assertRaises(RuntimeError):
                demo.direct("gemma4:12b", "question")

    def test_existing_copy_never_deleted(self):
        with patch.object(demo, "api", return_value={"key": demo.SHA256, "created": False}) as api:
            with self.assertRaises(RuntimeError), demo.uploaded(b"sample"):
                self.fail("Duplicate upload")
        self.assertEqual(api.call_count, 1)
        self.assertEqual(api.call_args.args[:2], ("POST", "files"))

    def test_only_new_test_document_removed_on_failure(self):
        with patch.object(demo, "api", return_value={"key": demo.SHA256, "created": True}) as api:
            with self.assertRaisesRegex(ValueError, "test failure"), demo.uploaded(b"sample"):
                raise ValueError("test failure")
        self.assertEqual(api.call_count, 2)
        api.assert_called_with("DELETE", "files/" + demo.SHA256)

    def test_wrong_direction_swapped_metrics_and_bad_anchor_fail(self):
        _, acc, f1 = demo.CASES[0]
        _, other_acc, other_f1 = demo.CASES[1]
        quote = f"A→B {acc} {f1} B→A {other_acc} {other_f1} Table 4: Results."
        hit = {"doc": demo.SHA256, "page": 5, "text": quote}
        claim = {
            "text": f"Accuracy {acc}, Weighted F1 {f1}.",
            "source": 1,
            "quote": quote,
            "start": 0,
            "end": len(quote),
        }
        result = {"sources": [hit], "claims": [claim]}
        self.assertTrue(demo.check_row(result, acc, f1))
        self.assertFalse(demo.check_row(result, other_acc, other_f1))
        claim["text"] = f"Accuracy {f1}, Weighted F1 {acc}."
        self.assertFalse(demo.check_row(result, acc, f1))
        claim.update(text=f"Accuracy {acc}, Weighted F1 {f1}.", start=1)
        self.assertFalse(demo.check_row(result, acc, f1))
        claim["start"] = 0
        hit["page"] = 6
        self.assertFalse(demo.check_row(result, acc, f1))
