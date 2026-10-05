import pandas as pd
from .config import DATA_PATH, CATEGORIES, PRIORITIES
from .preprocessing import normalize_text

REQUIRED_COLUMNS = ["ticket_id", "text", "category", "priority"]


def load_tickets(path=DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing_columns:
        raise ValueError(f"Required columns missing: {sorted(missing_columns)}")
    df = df[REQUIRED_COLUMNS].copy()
    for col in REQUIRED_COLUMNS:
        df[col] = df[col].replace(r"^\s*$", pd.NA, regex=True)
    df = df.dropna(subset=REQUIRED_COLUMNS)
    df["ticket_id"] = df["ticket_id"].astype(str)
    df["category"] = df["category"].str.strip().str.title()
    df["priority"] = df["priority"].str.strip().str.title()
    df = df[df.category.isin(CATEGORIES) & df.priority.isin(PRIORITIES)]
    df["normalized_text"] = df.text.map(normalize_text)
    df = df[df.normalized_text.ne("")].drop_duplicates("normalized_text").reset_index(drop=True)
    if df.empty:
        raise ValueError("No valid labeled tickets found after cleaning.")
    return df
