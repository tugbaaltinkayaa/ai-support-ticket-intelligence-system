from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics.pairwise import cosine_similarity
from .config import DATA_PATH, TEAM_BY_CATEGORY
from .data import load_tickets
from .preprocessing import normalize_text
from .sentiment import analyze_sentiment


class TicketIntelligence:
    def __init__(self, data_path=DATA_PATH):
        self.data_path = Path(data_path)
        self.tickets = load_tickets(self.data_path)
        self.category_model = self._classifier("category")
        self.priority_model = self._classifier("priority")
        self.category_model.fit(self.tickets.normalized_text, self.tickets.category)
        self.priority_model.fit(self.tickets.normalized_text, self.tickets.priority)
        self.search_vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)
        self.ticket_matrix = self.search_vectorizer.fit_transform(self.tickets.normalized_text)

    @staticmethod
    def _classifier(target):
        return Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), analyzer="word", min_df=1, sublinear_tf=True)),
            ("model", LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42)),
        ])

    def analyze(self, text: str, top_k: int = 3) -> dict:
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Ticket text must not be empty.")
        if len(text) > 5000:
            raise ValueError("Ticket text must be at most 5000 characters.")
        normalized = normalize_text(text)
        category = self.category_model.predict([normalized])[0]
        priority = self.priority_model.predict([normalized])[0]
        sentiment = analyze_sentiment(text)
        probabilities = self.category_model.predict_proba([normalized])[0]
        confidence = float(max(probabilities))
        priority_reasons = []
        lower = normalized
        if any(term in lower.split() for term in ("urgent", "immediately", "asap", "emergency")):
            priority_reasons.append("Urgency keyword detected")
            priority = "High"
        if sentiment["label"] == "Negative":
            priority_reasons.append("Negative sentiment; review recommended")
        similarities = cosine_similarity(self.search_vectorizer.transform([normalized]), self.ticket_matrix).ravel()
        order = similarities.argsort()[::-1]
        similar = []
        for idx in order if top_k > 0 else []:
            row = self.tickets.iloc[idx]
            if normalize_text(text) == row.normalized_text:
                continue
            similar.append({"ticket_id": row.ticket_id, "text": row.text, "category": row.category,
                            "priority": row.priority, "similarity": round(float(similarities[idx]), 4)})
            if len(similar) >= top_k:
                break
        return {"category": category, "category_confidence": round(confidence, 4),
                "priority": priority, "priority_confidence": round(float(max(self.priority_model.predict_proba([normalized])[0])), 4),
                "sentiment": sentiment, "suggested_team": TEAM_BY_CATEGORY.get(category, "General Support"),
                "priority_reasons": priority_reasons, "similar_tickets": similar}
