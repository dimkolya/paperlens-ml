"""Small, source-based checks for scope and variants in generated recommendations."""

import re
from decimal import Decimal, InvalidOperation

# E.g. a paper can compare the baseline algorithm with a specifically named variant.
# Changing the subject of that measurement changes the meaning of the result.
VARIANT = re.compile(r"\b(?:[A-Z][a-z]+ ){0,2}[A-Z][A-Za-z]+-[a-zA-Z]+ ([A-Z][\w-]{2,})\b")
DISPLAY = re.compile(r"\b(?:images?|vision|visual|pixel\w*|fid|fd-dino|imagenet)\b", re.I)
LANGUAGE = re.compile(
    r"\b(?:language model\w*|language diffusion|text generation|text diffusion|"
    r"nlp|perplexit\w*|language processing|on text|llms?)\b",
    re.I,
)


def preserve_variant(text, quote):
    """Keep the original full name when only that variant is the cited subject."""
    for match in VARIANT.finditer(quote):
        variant, base = match[0], match[1]
        if variant.casefold() in text.casefold() or variant.count(" ") < 2:
            continue
        token = re.compile(r"(?<![\w-])" + re.escape(base) + r"(?![\w-])", re.I)
        # Multiple subjects would make a replacement ambiguous.
        if token.search(quote.replace(variant, "")) or len(token.findall(text)) != 1:
            continue
        text = token.sub(lambda _: variant, text)
    return text


def ambiguous_variant(text, passage, start, end):
    """A pronoun can refer to a variant introduced in the previous sentence."""
    quote = passage[start:end]
    if not re.search(r"\bit\s+(?:improves|reduces|outperforms|beats|surpasses)\b", quote, re.I):
        return False
    context = passage[max(0, start - 260) : start]
    for match in VARIANT.finditer(context):
        variant, base = match[0], re.escape(match[1])
        if re.search(r"\b(?:vanilla|standard|original|baseline)\s+" + base + r"\b", quote, re.I):
            return variant.casefold() not in text.casefold()
    return False


TRAINING = re.compile(
    r"optimi[sz]er|(?:pre|re)?train(?:ing)?\b|tun(?:ing|e)|learning rate|batch size|"
    r"weight decay|hyperparameters?|regulari[sz]ation|warmup|gradients?|dropout",
    re.I,
)
EVALUATION = re.compile(r"\b(?:evaluation metrics?|metrics? (?:selection|choice))\b", re.I)
INFERENCE = re.compile(r"\b(?:inference|decoding|sampling)\b", re.I)


def applicable(role, domain, hit, start, end, *, focus=""):
    """Avoid transferring results between tasks in multi-application studies."""
    quote = hit["text"][start:end]
    if (
        EVALUATION.search(focus)
        and role != "choice"
        and re.search(r"\b(?:training|loss|batch size|cross.entropy|gradient)\b", quote, re.I)
    ):
        return False
    # A default with unnamed competitors does not describe when to switch.
    if (
        role == "alternative"
        and re.search(r"\bdefault\b", quote, re.I)
        and not re.search(r"\b(?:versus|vs|over|compared|than|against)\b", quote, re.I)
    ):
        return False
    if role == "check" and re.search(r"\b(?:we use|we train|we set|we tune)\b", quote, re.I):
        # A description of a procedure alone does not demonstrate a cost.
        if not re.search(
            r"\b(?:overhead|cost|time|memory|accuracy|performance|speed|latency|compared)\b",
            quote,
            re.I,
        ):
            return False
    if role in ("setup", "alternative"):
        # An alternative is a result in its own right. An adjacent paragraph about
        # images cannot make a perplexity measurement support image generation.
        target = hit["text"][max(0, start - 145) : end + 160] if role == "setup" else quote
        if DISPLAY.search(domain) and LANGUAGE.search(target) and not DISPLAY.search(target):
            return False
        if LANGUAGE.search(domain) and DISPLAY.search(target) and not LANGUAGE.search(target):
            return False
    if role != "setup":
        return True
    # A proposal on its own does not describe the settings used in an experiment.
    if re.search(
        r"\b(?:we|this paper) (?:propose[sd]?|present[s]?|introduce[sd]?)\b", quote, re.I
    ) and not re.search(r"\d", quote):
        return False
    if focus and not TRAINING.search(focus):
        if TRAINING.search(quote):
            return False
        # A training schedule may have many more steps than inference actually needs.
        if INFERENCE.search(focus) and not INFERENCE.search(quote):
            return False
    return True


SUPERSCRIPT = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹−⁻⁺", "0123456789--+")
SCI = re.compile(
    r"(?<![\d.,])(?:(\d+(?:[.,]\d+)?)\s*(?:[x×·*]\s*10\s*\^?\s*|[eE]\s*)|"
    r"10(?:\s*\^\s*|(?=[⁺⁻⁰¹²³⁴⁵⁶⁷⁸⁹−])))"
    r"([+−⁻⁺-]?[´\s]*[0-9⁰¹²³⁴⁵⁶⁷⁸⁹]{1,3})(?![0-9⁰¹²³⁴⁵⁶⁷⁸⁹])"
)


def normalize_notation(text, quote=None):
    """Normalize scientific notation. Recover a lost sign only from unique evidence."""

    def value(m):
        base = (m[1] or "1").replace(",", ".")
        if "." in base:
            base = base.rstrip("0").rstrip(".")
        power = re.sub(r"[´\s]", "", m[2].translate(SUPERSCRIPT))
        return base, int(power)

    if quote is not None:
        source = {value(m) for m in SCI.finditer(quote)}
    else:
        source = set()

    def exponent(m):
        base, power = value(m)
        if quote is not None and (base, power) not in source:
            matches = {p for x, p in source if x == base and abs(p) == abs(power)}
            if len(matches) != 1:
                raise ValueError("unverified exponent")
            power = matches.pop()
        return f"{base}e{power}"

    try:
        return SCI.sub(exponent, text)
    except ValueError:
        return ""


QUANTITY = re.compile(r"(?<![а-яa-z0-9])\d+(?:[.,]\d+)?(?:e[+-]?\d+)?(?:[kк])?", re.I)


def numbers(text):
    text = normalize_notation(text).translate(SUPERSCRIPT)
    text = text.lower().replace("−", "-").replace("–", "-").replace("‐", "-")
    words = "zero one two three four five six seven eight nine ten eleven twelve".split()
    text = re.sub(r"\b(" + "|".join(words) + r")\b", lambda m: str(words.index(m.group())), text)
    text = re.sub(r"(?<=\d)[ \u202f\u00a0](?=\d{3}\b)", "", text)
    values = {Decimal(0)} if re.search(r"\b(?:no|without) weight decay\b", text) else set()
    for word in QUANTITY.findall(text):
        try:
            k = word.endswith(("k", "к"))
            word = word[:-1] if k else word
            if re.fullmatch(r"[1-9]\d*,\d{3}", word):
                values.add(Decimal(word.replace(",", "")))
            value = Decimal(word.replace(",", "."))
            if not -60 <= value.adjusted() <= 60:
                continue
            values.add(value * 1000 if k else value)
        except InvalidOperation:
            continue
    return values


MEMORY = re.compile(r"(?<![\d.,])(\d+(?:[.,]\d+)?)\s*(?:г(?:и)?б|гигабайт\w*|gi?b)\b", re.I)
MEMORY_CONTEXT = re.compile(
    r"\b(?:vram|ram|memory (?:use|usage|footprint|efficiency|cost|saving\w*|consumption|"
    r"budget|constraint\w*|requirement\w*|limit\w*|overhead)|peak memory|gpu memory|"
    r"reduce\w* (?:the )?memory|saves? memory|memory[- ]efficient|видеопамят\w*|"
    r"потреблени\w* памяти|объ[её]м\w* памяти|нехватк\w* памяти)\b",
    re.I,
)
BUDGET = re.compile(
    r"(?:видеопамят|памяти\b|\bvram\b|memory (?:efficien|saving|budget|usage))", re.I
)
PERCENT = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:%|percent\b|процент\w*)", re.I)
UNSAFE = re.compile(r"https?://|www\.|arxiv[.:/]|<[^>]+>", re.I)


def memory_question(question):
    return MEMORY.search(question) or BUDGET.search(question)


def mentions_memory(text):
    return MEMORY.search(text) or MEMORY_CONTEXT.search(text)


def amounts(pattern, text):
    return {Decimal(m[1].replace(",", ".")) for m in pattern.finditer(text)}


def reversed_comparison(text, quote):
    """Catch the inverted subject of 'no alternative beats it' in Russian translation."""
    return bool(
        re.search(
            r"\bno (?:other |alternative |competing )*\w+\s+(?:beats?|outperforms?|surpasses?)\b",
            quote,
            re.I,
        )
        and re.search(r"\b(?:ни\s+од\w+|никт[оа])\b[^.!?]{0,80}\bне\s+уступ\w*", text, re.I)
    )


UNCERTAINTY = re.compile(r"\b(?:likely|possibly|perhaps|we hypothesize)\b", re.I)


def supported(text, quote, paper=""):
    """Check quantities in the cited sentence, not in an unrelated row of the same chunk."""
    if UNSAFE.search(text) or not numbers(text) <= numbers(quote + " " + paper):
        return False
    # A hypothesis about the cause is weaker than an established causal effect.
    if re.search(r"\b(?:так как|потому что|благодаря|из-за|за сч[её]т)\b", text, re.I):
        if re.search(
            r"even without (?:accounting|controlling)|regardless of|independent of", quote, re.I
        ):
            return False
        if UNCERTAINTY.search(quote) and not re.search(
            r"\b(?:может|мог\w*|вероятно|возможно|видимо|предполага\w*)\b", text, re.I
        ):
            return False
    if reversed_comparison(text, quote):
        return False
    return all(amounts(units, text) <= amounts(units, quote) for units in (MEMORY, PERCENT))


def dense_table(text):
    # PDF extraction sometimes concatenates entire columns in a single sentence.
    return len(list(MEMORY.finditer(text))) >= 5 or bool(
        re.search(r"(?:\b\d+(?:\.\d+)?\s+){5,}\d", text)
    )


def memory_note(question, claims):
    budgets = list(MEMORY.finditer(question))
    if not budgets:
        return ""
    value = budgets[-1][1].replace(",", ".")
    if any(Decimal(value) in amounts(MEMORY, c["quote"]) for c in claims):
        return ""
    return (
        f"В найденных цитатах нет замера для {value} ГБ. "
        "Проверь пиковую память на одном шаге с нужным размером батча."
    )


SAVINGS = re.compile(
    r"\b(?:reduce\w*|sav\w*|less|lower|decreas\w*|smaller|fits?|enabl\w*|single|"
    r"cut\w*|reduction|efficient\w*|эконом\w*|сниж\w*|уменьш\w*|вмещ\w*)\b",
    re.I,
)


def spans(text):
    """Sentence-like spans with exact offsets in the normalized PDF passage."""
    left = 0
    while left < len(text):
        end = min(left + 405, len(text))
        window = text[left:end]
        cut = re.search(r'[.!?][”")\]]?\s+(?=[А-ЯЁA-Z0-9«“])', window)
        # PDF extraction may put a lowercase continuation of another column
        # immediately after a caption. Keep the table, but stop at its caption.
        caption = re.search(
            r"\b(?:Table|Figure|Таблица|Рисунок)\s+\d+:\s+[^.!?]+\.\s+(?=[а-яёa-z])",
            window,
        )
        if caption and (not cut or caption.end() < cut.end()):
            cut = caption
        if cut:
            end = left + cut.end()
        elif end < len(text):
            split = text.rfind(" ", left + 280, end)
            if split != -1:
                end = split + 1
        value = text[left:end]
        if value.strip():
            yield left + len(value) - len(value.lstrip()), left + len(value.rstrip())
        left = end


def budget_evidence(question, hits):
    """Apply the same sentence-level eligibility check as the advice generator."""
    candidates = (h["text"][begin:end] for h in hits for begin, end in spans(h["text"]))
    sentences = {i: s for i, s in enumerate(candidates, 1) if not dense_table(s)}
    return bool(resource_options(question, sentences)["choice"])


def resource_options(question, sentences):
    """High memory consumption of a baseline is not evidence in favour of a solution."""
    budgets = list(MEMORY.finditer(question))
    limit = Decimal(budgets[-1][1].replace(",", ".")) if budgets else None
    relevant = {n: s for n, s in sentences.items() if mentions_memory(s)}
    measured = []
    potential = []
    for n, sentence in relevant.items():
        values = amounts(MEMORY, sentence)
        if limit is not None and (not values or max(values) > limit):
            continue
        if not SAVINGS.search(sentence):
            continue
        potential.append(n)
        if values:
            measured.append(n)
    return {
        "choice": measured or potential,
        "setup": measured,
        "alternative": potential,
        "check": list(relevant) if limit is None else measured,
    }


def joint_context(names, hit, start, end):
    context = hit["text"][max(0, start - 130) : end + 160]
    return all(re.search(r"(?<!\w)" + re.escape(name) + r"(?!\w)", context, re.I) for name in names)


def literal(text, quote):
    """Allow a short identifier or number copied from a passage without translation."""
    token = text.rstrip(".")
    return bool(
        re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.+-]{0,55}", token)
        and re.search(r"(?<!\w)" + re.escape(token) + r"(?!\w)", quote)
    )
