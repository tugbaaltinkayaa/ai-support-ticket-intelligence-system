import json
from .config import DATA_PATH, REPORTS_PATH
from .data import REQUIRED_COLUMNS


def profile(path=DATA_PATH):
    import pandas as pd
    raw = pd.read_csv(path)
    cleaned = raw.copy()
    result = {
        "rows": int(len(raw)), "columns": list(raw.columns),
        "missing_values": {k: int(v) for k, v in raw.isna().sum().items()},
        "duplicate_rows": int(raw.duplicated().sum()),
        "duplicate_texts": int(raw["text"].dropna().astype(str).str.strip().str.lower().duplicated().sum()),
        "category_distribution": {k: round(float(v), 4) for k, v in raw.category.value_counts(normalize=True).items()},
        "priority_distribution": {k: round(float(v), 4) for k, v in raw.priority.value_counts(normalize=True).items()},
        "cleaned_rows": int(len(cleaned.dropna(subset=REQUIRED_COLUMNS).drop_duplicates(subset=["text"]))),
    }
    return result


if __name__ == "__main__":
    REPORTS_PATH.mkdir(exist_ok=True)
    report = profile()
    out = REPORTS_PATH / "data_profile.json"
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    print(f"Saved {out}")
