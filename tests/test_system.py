from fastapi.testclient import TestClient
from src.preprocessing import normalize_text
from src.sentiment import analyze_sentiment
from src.model import TicketIntelligence
import api


def test_preprocessing_preserves_negation():
    assert normalize_text("I CAN'T LOGIN!!!") == "i can't login!"


def test_sentiment_baseline():
    assert analyze_sentiment("This is terrible and broken") ["label"] == "Negative"


def test_category_priority_and_similarity():
    engine = TicketIntelligence()
    result = engine.analyze("My card was charged twice, this is urgent!", top_k=2)
    assert result["category"] == "Billing"
    assert result["priority"] == "High"
    assert len(result["similar_tickets"]) == 2


def test_similarity_excludes_exact_query():
    engine = TicketIntelligence()
    text = engine.tickets.iloc[0].text
    result = engine.analyze(text, top_k=2)
    assert all(item["text"] != text for item in result["similar_tickets"])


def test_api_invalid_input():
    api._engine = None
    client = TestClient(api.app)
    assert client.post("/predict", json={"text": ""}).status_code == 422


def test_api_successful_prediction():
    api._engine = None
    client = TestClient(api.app)
    response = client.post("/predict", json={"text": "My card was charged twice", "top_k": 2})
    assert response.status_code == 200
    payload = response.json()
    assert payload["category"] == "Billing"
    assert payload["suggested_team"] == "Finance"
    assert len(payload["similar_tickets"]) == 2


def test_zero_similar_tickets():
    engine = TicketIntelligence()
    assert engine.analyze("Need help with a billing issue", top_k=0)["similar_tickets"] == []


def test_invalid_direct_input():
    engine = TicketIntelligence()
    try:
        engine.analyze("   ")
    except ValueError:
        return
    raise AssertionError("Expected empty input to fail")
