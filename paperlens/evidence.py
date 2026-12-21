"""Small, source-based checks for scope and variants in generated recommendations."""
import re

# E.g. a paper can compare the baseline algorithm with a specifically named variant.
# Changing the subject of that measurement changes the meaning of the result.
VARIANT = re.compile(r"\b(?:[A-Z][a-z]+ ){0,2}[A-Z][A-Za-z]+-[a-zA-Z]+ ([A-Z][\w-]{2,})\b")
DISPLAY = re.compile(r"\b(?:images?|vision|visual|pixel\w*|fid|fd-dino|imagenet)\b", re.I)
LANGUAGE = re.compile(r"\b(?:language model\w*|language diffusion|text generation|text diffusion|"
                      r"nlp|perplexit\w*|language processing|on text|llms?)\b", re.I)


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


def applicable(role, domain, hit, start, end):
    """Avoid a recipe from a different task in studies covering several applications."""
    if role != "setup":
        return True
    target = hit["text"][max(0, start-145):end+160]
    if DISPLAY.search(domain) and LANGUAGE.search(target) and not DISPLAY.search(target):
        return False
    if LANGUAGE.search(domain) and DISPLAY.search(target) and not LANGUAGE.search(target):
        return False
    return True
