"""Hybrid retrieval over Qdrant neighbors, lexical hits and named papers."""

import json
import math
import re
import threading
import time
from array import array
from collections import Counter

import numpy as np

from . import library, models, vectors
from .planner import Plan, is_overview, plan

TOKEN = re.compile(r"[^\W_]+(?:[./-][^\W_]+)*", re.UNICODE)
STOP = set(
    """a an the its i of and or with for is how in at to does what on do why this which that are for
что за и на у от по в во как для когда почему при чем именно это каких какой между
какие этих где об о а из так в чем ли такой или нужно же объясни чем мне про какой к""".split()
)
# Small bilingual index vocabulary. Only search terms, never generated answers.
LEXICON = {
    "параметр": "parameters",
    "обучаем": "trainable",
    "замораж": "frozen freeze",
    "вес": "weights",
    "градиент": "gradient",
    "ранг": "rank",
    "матриц": "matrix matrices",
    "дообуч": "fine-tuning finetuning",
    "памят": "memory",
    "квант": "quantization",
    "остаточ": "residual",
    "пропуск": "skip shortcut",
    "соединен": "connections",
    "генератор": "generator",
    "дискриминатор": "discriminator",
    "изображ": "image",
    "текст": "text",
    "патч": "patches",
    "фрагмен": "passages",
    "языков": "language",
    "маскир": "masked masking",
    "масок": "masked",
    "предобуч": "pre-training pretraining",
    "задач": "tasks",
    "предложен": "sentence",
    "вниман": "attention",
    "линейн": "linear",
    "забыван": "forgetting forget",
    "эксперт": "experts",
    "маршрут": "routing router",
    "разреж": "sparse sparsity",
    "сэмплир": "sampling sampler",
    "семплир": "sampling sampler",
    "дистилл": "distillation",
    "голов": "heads",
    "позицион": "positional encoding",
    "поиск": "retrieval",
    "токен": "token",
    "артикул": "rare terms exact matching identifiers",
    "идентификатор": "identifiers terms",
    "шум": "noise",
    "диффуз": "diffusion",
    "латентн": "latent",
    "пространств": "space data",
    "обратн": "reverse",
    "прямо": "forward",
    "оптимиз": "optimization optimizer optimizers",
    "тренир": "training train",
    "обучен": "training",
    "ускор": "speed acceleration fast",
    "видеопам": "memory gpu",
    "генер": "generation sampling",
    "шаг": "steps",
    "размер": "size",
    "батч": "batch",
    "семпл": "sampling sampler",
    "сэмпл": "sampling sampler",
    "расписан": "schedule",
    "модел": "models",
    "извлеч": "retrieval",
    "момент": "moment",
    "смещен": "bias",
    "обновл": "update",
    "рекуррен": "recurrence",
}
B = 0.75
K1 = 1.4
TOP_K = 7
ADVICE_K = 15


def tokens(text):
    return [
        s for s in TOKEN.findall(text.casefold().replace("ё", "е")) if s not in STOP and len(s) > 1
    ]


def terms_for(text):
    words = tokens(text)
    expanded = set(words)
    for word in words:
        for stem, translations in LEXICON.items():
            if word.startswith(stem):
                expanded.update(translations.split())
    return expanded


GENERIC = set(
    """model models training train techniques technique method methods example
examples approach approaches selection task tasks choose recommend use using best used better choice
machine learning deep experiment experiments benchmark between comparison problem would should
practical optimization configuration efficient effective strategy large neural network""".split()
)
# Additional forms for title matching. No model or article gets a fixed relevance score.
FORMS = {
    "optimizer": "optimizers optimization optimiser",
    "optimizers": "optimizer optimization",
    "diffusion": "diffusions denoising",
    "detection": "detector detectors",
    "retrieval": "retriever retrieve rag",
    "rag": "retrieval retriever",
    "fine-tuning": "finetuning tuning adaptation",
    "transformer": "transformers",
    "transformers": "transformer",
    "language": "llm llms",
    "llm": "language llms",
    "memory": "vram footprint",
    "steps": "step few-step",
    "image": "images",
    "quantization": "quantized quantize",
    "speed": "fast faster latency",
    "segmentation": "segment",
    "ranking": "reranking re-ranking",
}
COMPARED = re.compile(
    r"\b(?:outperform\w*|beat[s]?|beaten|better than|compared? with|compared? to|"
    r"baseline[s]?|default|recommend\w*|winners?|performs? best|best performance|"
    r"we (?:compare|find|observe|evaluate)|our results|we conclude|ablation|trade-off)\b",
    re.I,
)
RUN = re.compile(
    r"\b(?:learning rates?|weight decay|batch size|warm[- ]?up|memory footprint|"
    r"sampling steps?|inference steps?|peak memory|rank of|rank is|[0-9]+[- ]bit)\b",
    re.I,
)
SETTING = re.compile(
    r"\b(?:we (?:train|set|use|adopt|finetune|fine-tune)|trained (?:with|using)|"
    r"optimi[sz]er|we (?:set|choose|fix)|training hyperparameters)\b",
    re.I,
)
SETUP = re.compile(
    r"\b(?:we (?:trained|use[d]?|train|fine-tun\w*|set|optimize[d]?)|"
    r"trained with|training details|implementation details|learning rate|batch size|"
    r"weight decay|inference steps|hyperparameters|training setup)\b",
    re.I,
)
RESULT = re.compile(
    r"\b(?:improves?|outperform\w*|beat[s]?|surpass\w*|achiev\w*|lower|higher|"
    r"reduce\w*|faster|slower|better than|worse than|wins?|drops?)\b.{0,120}?\d+(?:\.\d+)?\s*[%×]",
    re.I,
)
TRADEOFF = re.compile(
    r"wall.clock|reaches?.{0,80}(?:earlier|sooner|later)|per.step (?:compute|cost)|"
    r"real.time|slower|fixed.{0,30}budget|less training time|quality.{0,25}trade.off",
    re.I,
)
BIBLIOGRAPHY = re.compile(r"\b(?:19|20)\d\d\b")
TABLE = re.compile(r"\b\d+\.\d+\b")


# Identify an explicit target modality from the query. A paper can cover several.
# This uses words from each study, never a fixed list of allowed titles or IDs.
MODALITIES = (
    (
        re.compile(r"\b(?:text(?:ual)?|language|nlp|llms?)\b(?![- ]to[- ])", re.I),
        re.compile(
            r"\b(?:language model\w*|language diffusion|text generation|text diffusion|"
            r"nlp|perplexit\w*|language processing|on text|llms?)\b",
            re.I,
        ),
    ),
    (
        re.compile(r"\b(?:images?|vision|photographs?|pictures?)\b", re.I),
        re.compile(
            r"\b(?:images?|imagery|image-based|visual|vision|pixel\w*|fid|fd-dino|imagenet)\b", re.I
        ),
    ),
    (
        re.compile(r"\b(?:tabular|spreadsheet)\b", re.I),
        re.compile(r"\b(?:tabular|structured data|categorical features|boosting)\b", re.I),
    ),
    (
        re.compile(r"\b(?:speech|audio|acoustic|voice)\b", re.I),
        re.compile(r"\b(?:speech|audio|acoustic|voice|asr)\b", re.I),
    ),
)


def concept(text):
    words = set(tokens(text)) - GENERIC
    return words | {w for x in words for w in FORMS.get(x, "").split()}


def contains(question, word):
    suffix = r"[а-яё]*" if re.search("[а-яё]", word) else ""
    return bool(re.search(r"(?<!\w)" + re.escape(word) + suffix + r"(?!\w)", question))


def targets(question, documents):
    """Match the longest non-overlapping names, e.g. CLIP vs EVA-CLIP and LoRA vs LoRA+."""
    q = question.casefold().replace("ё", "е")
    exact, suggested, occupied = [], [], set()
    for key, doc in sorted(documents.items(), key=lambda pair: -len(pair[1]["short"])):
        if not doc["arxiv"]:
            continue
        name = doc["short"].casefold()
        spans = [m.span() for m in re.finditer(r"(?<!\w)" + re.escape(name) + r"(?!\w)", q)]
        matches = [(a, b) for a, b in spans if not occupied.intersection(range(a, b))]
        if matches or (doc["arxiv"] and doc["arxiv"].split("v")[0] in q):
            for a, b in matches:
                occupied.update(range(a, b))
            exact.append(key)
        elif any(contains(q, s.casefold()) for s in json.loads(doc["terms"])):
            suggested.append(key)
    return [k for k in documents if k in exact], suggested


def arxiv_url(identifier):
    if identifier and re.fullmatch(r"\d{4}\.\d{4,5}v\d+", identifier):
        return "https://arxiv.org/abs/" + identifier
    return None


class LexicalIndex:
    """Keep immutable postings for papers. Recompute BM25 statistics over both partitions."""

    def __init__(self, rows, base=None):
        postings = {}
        length = np.zeros(len(rows), dtype=np.float32)
        offset = base.size if base else 0
        for i, row in enumerate(rows):
            terms = Counter(tokens(row["text"]))
            length[i] = sum(terms.values())
            for term, freq in terms.items():
                if term not in postings:
                    postings[term] = (array("I"), array("f"))
                indices, counts = postings[term]
                indices.append(offset + i)
                counts.append(freq)
        layer = {
            term: (np.frombuffer(pos, dtype=np.uint32), np.frombuffer(freq, dtype=np.float32))
            for term, (pos, freq) in postings.items()
        }
        self.layers = (*base.layers, layer) if base else (layer,)
        self.length = np.concatenate((base.length, length)) if base else length
        self.size = len(self.length)
        self.k = K1 * (1 - B + B * self.length / max(1, self.length.mean()))

    def score(self, terms):
        out = np.zeros(self.size, dtype=np.float32)
        for t in sorted(terms):
            postings = [layer[t] for layer in self.layers if t in layer]
            n = sum(len(indices) for indices, _ in postings)
            if not n:
                continue
            idf = math.log(1 + (self.size - n + 0.5) / (n + 0.5))
            for indices, tf in postings:
                out[indices] += idf * tf * (1 + K1) / (tf + self.k[indices])
        return out


class Index:
    def __init__(self, rows, base=None):
        self.documents = {}
        self.ranges = {}
        self.titles = {}
        self.leads = {}
        self.signals = {}
        self.measured_vision = set()
        self.rows = rows
        ids = [vectors.point_id(r["doc"], r["n"], r["title"], r["builtin"]) for r in rows]
        self.point_ids = base.point_ids + ids if base else ids
        self.by_id = {pid: i for i, pid in enumerate(self.point_ids)}
        self.builtins = {r["doc"] for r in rows if r["builtin"]}
        if base:
            self.builtins |= base.builtins
        self.lexical = LexicalIndex(rows, base.lexical if base else None)
        self.quality = np.zeros(len(rows), dtype=np.float32)
        self.comparison = np.zeros(len(rows), dtype=np.float32)
        self.setup = np.zeros(len(rows), dtype=np.float32)
        self.recipe = np.zeros(len(rows), dtype=np.float32)
        for i, row in enumerate(rows):
            key, text = row["doc"], row["text"]
            if key not in self.documents:
                self.documents[key] = row
                self.ranges[key] = []
                self.titles[key] = concept(row["short"] + " " + row["title"])
                self.leads[key] = concept(text)
            self.ranges[key].append(i)
            if row["builtin"]:
                if len(TABLE.findall(text)) > 15:
                    self.quality[i] -= 0.08
                if len(BIBLIOGRAPHY.findall(text)) >= 6:
                    self.quality[i] -= 0.135
                if len(text) < 130:
                    self.quality[i] -= 0.09
            self.comparison[i] = min(3, len(COMPARED.findall(text))) / 3
            self.setup[i] = min(3, len(SETUP.findall(text))) / 3
            if re.search(r"\d", text) and SETTING.search(text):
                self.recipe[i] = min(3, len(set(s.lower() for s in RUN.findall(text)))) / 3

        image_metrics = re.compile(r"\b(?:FID|FD-DINO|PSNR|SSIM|CLIP score|GenEval)\b", re.I)
        for key, positions in self.ranges.items():
            title = self.documents[key]["title"]
            if sum(bool(image_metrics.search(rows[i]["text"])) for i in positions) >= 2:
                self.measured_vision.add(key)
            summary = title + " " + rows[positions[0]]["text"]
            tags = {i for i, (_, evidence) in enumerate(MODALITIES) if evidence.search(summary)}
            # A vision paper may mention language models solely as text encoders
            # or as earlier work. Check actual objectives and evaluation metrics.
            if 0 in tags and 1 in tags and not MODALITIES[0][1].search(title):
                measures = re.compile(
                    r"\b(?:perplexity|BPC|bits per (?:character|token)|"
                    r"text generation|next.token prediction)\b",
                    re.I,
                )
                if not any(measures.search(rows[i]["text"]) for i in positions):
                    tags.remove(0)
            if key in self.measured_vision:
                tags.add(1)
            self.signals[key] = tags

        if base:
            # Personal documents follow the fixed collection. Reuse its large arrays and postings.
            offset = len(base.rows)
            self.rows = base.rows + rows
            self.ranges = base.ranges | {
                key: [i + offset for i in positions] for key, positions in self.ranges.items()
            }
            self.documents = base.documents | self.documents
            self.titles = base.titles | self.titles
            self.leads = base.leads | self.leads
            self.signals = base.signals | self.signals
            self.measured_vision |= base.measured_vision
            self.quality = np.concatenate((base.quality, self.quality))
            self.comparison = np.concatenate((base.comparison, self.comparison))
            self.setup = np.concatenate((base.setup, self.setup))
            self.recipe = np.concatenate((base.recipe, self.recipe))

    def scope(self, domain, allowed):
        kinds = {i for i, (query, _) in enumerate(MODALITIES) if query.search(domain)}
        if not kinds:
            return set()
        if kinds == {1} and re.search(r"generat|synthesi|diffusion", domain, re.I):
            measured = self.measured_vision.intersection(allowed)
            if measured:
                return measured
        return {key for key in allowed if kinds & self.signals[key]}

    def _similarity(self, queries, allowed, extra):
        if allowed == self.builtins:
            scope = vectors.BUILTIN_SCOPE
        elif allowed == self.documents.keys():
            scope = None
        else:
            scope = vectors.where_docs(allowed)
        scores = vectors.store().search(models.embed_queries(queries), scope, extra)
        # Keep the existing row order for BM25, citation offsets and tie-breaking.
        sims = np.full((len(self.rows), len(queries)), -1.0, dtype=np.float32)
        indices = [
            self.by_id[pid]
            for pid in scores[0]
            if pid in self.by_id and self.rows[self.by_id[pid]]["doc"] in allowed
        ]
        if not indices:
            raise vectors.QdrantError("Обновите индекс Qdrant перезапуском PaperLens.")
        for column, scores_for_query in enumerate(scores):
            sims[indices, column] = [scores_for_query[self.point_ids[i]] for i in indices]
        return sims, indices

    def _ranking(self, q, proposal, candidates, explicit, suggested, baseline, allowed):
        advice = proposal.intent == "advice"
        queries = list(dict.fromkeys(t for t in (q, proposal.english, *proposal.queries) if t))
        if baseline:
            sims, indices = self._similarity([q], allowed, set())
            raw = sims[:, 0]
            return raw, raw, np.zeros_like(raw), raw, None, indices
        # The original wording and translation have priority over speculative expansions.
        core = terms_for(q + " " + proposal.english)
        extra = terms_for(" ".join(proposal.keywords)) - core
        lexical = self.lexical.score(core) + (0.44 if advice else 1.0) * self.lexical.score(extra)
        lex_scaled = lexical / max(float(lexical[candidates].max()), 5.0)
        # Keep rare identifiers and every passage of explicitly named studies in the pool.
        best = np.asarray(candidates)
        if len(best) > vectors.NEIGHBORS:
            best = best[np.argpartition(-lexical[best], vectors.NEIGHBORS)[: vectors.NEIGHBORS]]
        seeds = {self.point_ids[i] for i in best if lexical[i] > 0}
        for key in set(explicit) & allowed:
            seeds.update(self.point_ids[i] for i in self.ranges[key])
        survey = proposal.intent == "overview"
        subject = concept(proposal.english or q) if survey else set()
        if survey:
            # HNSW may find a passing mention in the discussion and miss the definition.
            # Score a matching paper's opening with the same query before picking passages.
            for key in allowed:
                if subject & self.titles[key] and self.documents[key]["builtin"]:
                    seeds.add(self.point_ids[self.ranges[key][0]])
        sims, indices = self._similarity(queries, allowed, seeds)
        raw = sims[:, 0]
        sim = raw if len(queries) == 1 else np.maximum(raw, 0.45 * raw + 0.55 * sims[:, 1])
        if advice:
            sim = np.maximum(sim, 0.40 * sim + 0.60 * sims.max(axis=1))
        scores = 0.79 * sim + 0.21 * lex_scaled + self.quality
        domain, focus = concept(proposal.domain), concept(proposal.focus)
        topic = concept(proposal.english) - focus
        in_scope = self.scope(proposal.domain, self.documents) if advice else set()
        for key, positions in self.ranges.items():
            bonus = 0.0
            if key in explicit:
                bonus += 0.112 if advice else 0.17
            elif key in suggested:
                bonus += 0.038 if advice else 0.055
            if advice:
                if in_scope:
                    bonus += 0.056 if key in in_scope else -0.058
                title, abstract = self.titles[key], self.leads[key]
                domain_match = bool(domain & title)
                focus_match = bool(focus & title)
                bonus += 0.054 * domain_match + 0.028 * focus_match
                if domain_match and focus_match and domain - focus:
                    bonus += 0.06
                if domain and not domain_match:
                    bonus += 0.033 if domain & abstract else -0.045
                if topic & title:
                    bonus += 0.015
                if focus & abstract:
                    bonus += 0.022
            if survey:
                bonus += 0.029 * min(3, len(subject & self.titles[key]))
            if self.documents[key]["builtin"]:
                scores[positions[0]] += 0.115 if survey else (0.03 if advice else 0.065)
            scores[positions] += bonus
        phrases = [kw.lower() for kw in proposal.keywords if " " in kw]
        if phrases:
            for i in indices:
                text = self.rows[i]["text"].lower()
                n = sum(kw in text for kw in phrases)
                scores[i] += (0.023 if advice else 0.046) * min(n, 3)
        setup_scores = None
        if advice:
            # A passage that actually discusses a combination can be more useful
            # than either paper introducing the individual methods.
            if len(explicit) >= 2:
                joint = np.ones(len(self.rows), dtype=bool)
                for key in explicit:
                    words = tokens(self.documents[key]["short"])
                    for word in words:
                        joint &= self.lexical.score({word}) > 0
                scores[joint] += 0.21
            scores += 0.043 * self.comparison + 0.022 * self.setup
            # A second ranking favours reproducible settings from the same problem domain.
            setup_scores = (
                scores + 0.073 * self.setup + 0.132 * self.recipe - 0.05 * self.comparison
            )
            if proposal.queries:
                setup_scores += 0.22 * (sims[:, -1] - sim)
        return raw, sim, lexical, scores, setup_scores, indices

    def catalogue(self, result, selected, size=62):
        """Shortlist related titles, including foundational papers with less similar snippets."""
        allowed = set(self.documents) if selected is None else set(selected) & self.documents.keys()
        domain = concept(result.get("domain", ""))
        focus = concept(result.get("focus", ""))
        concepts = concept(result.get("english", ""))
        hits = result["sources"]
        aligned = self.scope(result.get("domain", ""), allowed)
        if len(aligned) >= 5:
            specific = {k for k in aligned if (self.titles[k] | self.leads[k]) & domain}
            allowed = specific if len(specific) >= 6 else aligned
        scores = Counter()
        topics = Counter(self.documents[h["doc"]].get("topic") for h in hits[:6])
        main = topics.most_common(1)[0][0]
        for j, hit in enumerate(hits):
            scores[hit["doc"]] = max(scores[hit["doc"]], 2.8 - j / 14)
        for key in allowed:
            title, lead = self.titles[key], self.leads[key]
            scores[key] += 1.15 * len(title & domain) + 0.5 * len(title & focus)
            scores[key] += 0.4 * len(title & concepts) + 0.28 * len(lead & domain)
            if main and self.documents[key].get("topic") == main:
                scores[key] += 0.8
        # Include the primary paper when a variant ranks highly, e.g. a model + adapter.
        candidates = " | ".join(h["short"] for h in hits)
        for key in allowed:
            name = self.documents[key]["short"]
            if len(name) >= 3 and re.search(
                r"(?<!\w)" + re.escape(name) + r"(?!\w)", candidates, re.I
            ):
                scores[key] += 1.8
        if result.get("mode") == "overview":
            # Mentions in independent works point to primary papers whose titles may
            # use very different vocabulary. Never count them as evidence themselves.
            mentions = Counter()
            for h in {h["doc"]: h for h in hits}.values():
                words = tokens(h["text"])
                mentions.update(
                    {
                        " ".join(words[j : j + n])
                        for n in (1, 2, 3)
                        for j in range(len(words) - n + 1)
                    }
                )
            for key in allowed:
                name = self.documents[key]["short"].casefold()
                if len(name) >= 3 and name not in GENERIC:
                    votes = max(mentions[name], mentions[name + "s"])
                    scores[key] += min(3, votes) * 1.15
        ranked = sorted(allowed, key=lambda k: (-scores[k], self.documents[k]["short"]))
        return [self.documents[k] for k in ranked[:size] if scores[k] > 0]

    def refine(self, query, selected, priority, seen, size=5, domain="", purpose=""):
        """One targeted follow-up over the same local scope, including neighbouring settings."""
        eligible = (
            set(self.documents) if selected is None else set(selected) & self.documents.keys()
        )
        positions = [i for key, ids in self.ranges.items() if key in eligible for i in ids]
        if not positions:
            return []
        named, suggested = targets(query, self.documents)
        suggested = list(set(suggested) | set(named))
        raw, sim, lex, rank, _, indices = self._ranking(
            query, Plan(), positions, priority, suggested, False, eligible
        )
        all_terms = concept(query)
        domain_terms = concept(domain)
        for key in eligible:
            overlap = len(self.titles[key] & all_terms)
            if domain_terms:
                strength = (
                    0.065
                    if domain_terms & self.titles[key]
                    else (0.028 if domain_terms & self.leads[key] else -0.075)
                )
                rank[self.ranges[key]] += strength
            rank[self.ranges[key]] += min(0.072, 0.023 * overlap)
        if purpose == "definition":
            for key in eligible:
                if self.documents[key]["builtin"]:
                    rank[self.ranges[key][0]] += 0.17
        if purpose == "comparison":
            rank += 0.080 * self.comparison
            for key in priority:
                rank[self.ranges[key][0]] += 0.062
                for i in self.ranges[key]:
                    text = self.rows[i]["text"]
                    # Prefer direct measured outcomes and resource trade-offs over introductions.
                    if RESULT.search(text):
                        rank[i] += 0.148
                    if TRADEOFF.search(text):
                        rank[i] += 0.141
        if purpose == "recipe" or SETUP.search(query):
            rank += 0.055 * self.setup + 0.148 * self.recipe
            # A paper may end a page with the method name and continue with its settings.
            for key in priority:
                for i in self.ranges[key]:
                    if self.recipe[i] >= 0.66:
                        rank[i] += 0.085
        chosen, counts = [], Counter()
        for i in sorted(indices, key=lambda x: (-rank[x], x)):
            row = self.rows[i]
            key = row["doc"]
            if (key, row["n"]) in seen or counts[key] >= (3 if purpose else 2) or sim[i] < 0.30:
                continue
            chosen.append(i)
            counts[key] += 1
            if len(chosen) == size:
                break
        return self._hits(chosen, raw, sim, lex, rank)

    def _select_advice(self, order, setup_order, explicit, limit):
        chosen = []
        counts = Counter()

        def take(seq, n, cap, avoid_overlap=True):
            for i in seq:
                row = self.rows[i]
                if n <= 0 or len(chosen) >= limit:
                    return
                if i in chosen or counts[row["doc"]] >= cap:
                    continue
                if avoid_overlap and any(
                    self.rows[j]["doc"] == row["doc"]
                    and self.rows[j]["page"] == row["page"]
                    and abs(self.rows[j]["n"] - row["n"]) < 2
                    for j in chosen
                ):
                    continue
                chosen.append(i)
                counts[row["doc"]] += 1
                n -= 1

        take(order, 2, 1)
        for key in explicit:
            take((i for i in order if self.rows[i]["doc"] == key), 1, 1)
        for key in explicit:
            take((i for i in setup_order if self.rows[i]["doc"] == key), 1, 2, False)
        take(order, 5, 2)
        take(setup_order, 4, 3)
        take(order, 3, 1)
        take(order, limit, 4, False)
        take(setup_order, limit, limit, False)
        return chosen

    def retrieve(
        self,
        question,
        selected=None,
        limit=None,
        baseline=False,
        previous="",
        hint="",
        *,
        on_plan=None,
        shortlist=False,
    ):
        start = time.perf_counter()
        allowed = set(self.documents) if selected is None else set(selected) & self.documents.keys()
        if not allowed:
            raise ValueError("Нет документов для поиска. Добавьте файл или запустите Setup.cmd.")
        proposal = Plan(intent="overview" if not baseline and is_overview(question) else "fact")
        if not baseline and any(self.documents[key]["arxiv"] for key in allowed):
            proposal = plan(question, previous, hint)
        if on_plan:
            on_plan(proposal)
        if not proposal.continuation:
            previous = ""
        q = (previous + " " + question).strip()
        named, suggested = targets(q, self.documents)
        advice = proposal.intent == "advice"
        overview = proposal.intent == "overview"
        if limit is None:
            limit = 16 if overview else (ADVICE_K if advice else (12 if shortlist else TOP_K))
        compare = not (baseline or advice or overview) and len(named) > 1
        if compare and not set(named).issubset(allowed):
            raise ValueError("Для сравнения нужны полные тексты всех указанных статей.")
        if compare and len(named) > 4:
            raise ValueError("Разделите сравнение на группы до четырёх статей.")
        candidates = [
            i for key, positions in self.ranges.items() if key in allowed for i in positions
        ]
        explicit = [d for d in named if d in allowed][:limit]
        raw, sim, lexical, scores, setup, indices = self._ranking(
            q, proposal, candidates, explicit, suggested, baseline, allowed
        )
        order = sorted(indices, key=lambda i: (-scores[i], i))
        chosen = []
        if overview:
            # One strong passage per paper before allowing repeated hits.
            represented = set()
            for i in order:
                key = self.rows[i]["doc"]
                if key not in represented:
                    represented.add(key)
                    chosen.append(i)
                if len(chosen) == min(limit, 12):
                    break
        elif advice:
            setup_order = sorted(indices, key=lambda i: (-setup[i], i))
            chosen = self._select_advice(order, setup_order, explicit, limit)
        elif compare:
            by_doc = [[i for i in order if self.rows[i]["doc"] == key] for key in explicit]
            for entries in by_doc:
                chosen.append(entries[0])
            for entries in by_doc:
                if len(chosen) >= limit or len(entries) < 2:
                    continue
                abstract = next(
                    (
                        i
                        for i in entries
                        if self.rows[i]["n"] == 1 and self.rows[i]["builtin"] and i not in chosen
                    ),
                    None,
                )
                chosen.append(abstract if abstract is not None else entries[1])
            for entries in by_doc:
                extra = next((i for i in entries if i not in chosen), None)
                if extra is not None and len(chosen) < limit:
                    chosen.append(extra)
        for i in order:
            if len(chosen) >= limit:
                break
            if i not in chosen:
                chosen.append(i)
        hits = self._hits(chosen, raw, sim, lexical, scores)
        return {
            "sources": hits,
            "named": [self.documents[k]["short"] for k in explicit],
            "pool": len(candidates),
            "vector_db": "Qdrant",
            "candidate_count": len(indices),
            "documents": len(allowed),
            "english": proposal.english,
            "mode": proposal.intent,
            "queries": list(proposal.queries),
            "domain": proposal.domain,
            "focus": proposal.focus,
            "previous": previous,
            "outside": proposal.outside and all(self.documents[k]["builtin"] for k in allowed),
            "found_papers": len({h["doc"] for h in hits}),
            "search_ms": round((time.perf_counter() - start) * 1000),
        }

    def _hits(self, chosen, raw, sim, lexical, scores):
        hits = []
        for number, i in enumerate(chosen, 1):
            row = self.rows[i]
            hits.append(
                {
                    **{
                        k: row[k]
                        for k in (
                            "doc",
                            "n",
                            "page",
                            "text",
                            "short",
                            "title",
                            "arxiv",
                            "filename",
                            "year",
                            "authors",
                        )
                    },
                    "id": number,
                    "url": arxiv_url(row["arxiv"]),
                    "cosine": round(float(raw[i]), 4),
                    "semantic": round(float(sim[i]), 4),
                    "bm25": round(float(lexical[i]), 3),
                    "score": round(float(scores[i]), 4),
                }
            )
        return hits


_collection = None
_cache = None
_mutex = threading.Lock()


def invalidate(*, uploads_only=False):
    global _collection, _cache
    with _mutex:
        _cache = None
        if not uploads_only:
            _collection = None
        plan.cache_clear()


def current_index(*, builtin_only=False):
    """An upload must not mean tokenizing all the original papers again."""
    global _collection, _cache
    with _mutex:
        if _collection is None and _cache is None:
            rows = library.passages(builtin=True)
            if rows:
                _collection = Index(rows)
        if builtin_only:
            if _collection is None:
                raise ValueError("Для этой проверки нужна подборка arXiv.")
            return _collection
        if _cache is None:
            uploads = library.passages(builtin=False)
            _cache = Index(uploads, _collection) if uploads else _collection
        if _cache is None:
            raise ValueError("Нет документов для поиска. Добавьте файл или запустите Setup.cmd.")
        return _cache
