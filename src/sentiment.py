from .preprocessing import normalize_text

POSITIVE = {"good", "great", "excellent", "thank", "thanks", "happy", "love", "helpful", "resolved", "appreciate", "perfect", "quick"}
NEGATIVE = {"bad", "angry", "upset", "frustrated", "terrible", "worst", "broken", "failed", "failure", "charged", "wrong", "never", "urgent", "stolen", "lost", "can't", "cannot", "refund", "problem", "issue", "error", "late", "missing", "twice"}
NEGATORS = {"not", "no", "never", "can't", "cannot", "isn't", "don't", "doesn't"}


def analyze_sentiment(text: str) -> dict:
    tokens = normalize_text(text).split()
    score = 0
    for index, token in enumerate(tokens):
        weight = 1 if token in POSITIVE else -1 if token in NEGATIVE else 0
        if index and tokens[index - 1] in NEGATORS:
            weight *= -1
        score += weight
    label = "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"
    return {"label": label, "score": score, "method": "English lexicon baseline"}
