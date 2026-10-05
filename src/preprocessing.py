import re
import unicodedata


def normalize_text(text: str) -> str:
    """Normalize Unicode, casing and whitespace while preserving negation/punctuation cues."""
    value = unicodedata.normalize("NFKC", str(text)).lower().strip()
    value = re.sub(r"[^\w\s!?'.-]", " ", value, flags=re.UNICODE)
    value = re.sub(r"([!?])\1+", r"\1", value)
    return re.sub(r"\s+", " ", value).strip()
