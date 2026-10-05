import json
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, confusion_matrix
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics.pairwise import cosine_similarity
from .config import DATA_PATH, REPORTS_PATH
from .data import load_tickets


def classification_report(y_true, y_pred, labels):
    p, r, f, _ = precision_recall_fscore_support(y_true, y_pred, labels=labels, average="macro", zero_division=0)
    return {"accuracy": float(accuracy_score(y_true, y_pred)), "macro_precision": float(p),
            "macro_recall": float(r), "macro_f1": float(f),
            "labels": labels, "confusion_matrix": confusion_matrix(y_true, y_pred, labels=labels).tolist()}


def evaluate(path=DATA_PATH, k=3):
    df = load_tickets(path)
    train_idx, test_idx = train_test_split(np.arange(len(df)), test_size=0.25, random_state=42, stratify=df.category)
    train, test = df.iloc[train_idx], df.iloc[test_idx]
    report = {"dataset_rows": len(df), "test_rows": len(test), "split": "stratified category, 75/25, random_state=42", "classification": {}}
    for target in ("category", "priority"):
        pipe = Pipeline([("tfidf", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)),
                         ("model", LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42))])
        pipe.fit(train.normalized_text, train[target])
        labels = sorted(df[target].unique())
        report["classification"][target] = classification_report(test[target], pipe.predict(test.normalized_text), labels)
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
    matrix = vectorizer.fit_transform(train.normalized_text)
    hits, precisions, recalls = 0, [], []
    for _, query in test.iterrows():
        sims = cosine_similarity(vectorizer.transform([query.normalized_text]), matrix).ravel()
        top = np.argsort(sims)[::-1][:min(k, len(train))]
        relevant = train.category.to_numpy() == query.category
        found = int(relevant[top].sum())
        hits += int(found > 0)
        precisions.append(found / max(1, len(top)))
        recalls.append(found / max(1, int(relevant.sum())))
    report["similarity"] = {"method": "TF-IDF cosine; same category used as relevance proxy",
                            "k": k, "precision_at_k": float(np.mean(precisions)), "recall_at_k": float(np.mean(recalls)),
                            "queries_with_relevant_hit_rate": hits / len(test)}
    return report


if __name__ == "__main__":
    REPORTS_PATH.mkdir(exist_ok=True)
    report = evaluate()
    (REPORTS_PATH / "evaluation.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
