from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.model import TicketIntelligence

app = FastAPI(title="AI Support Ticket Intelligence API", version="1.0.0",
              description="Classify and analyze support tickets. Predictions are decision support, not automated actions.")
_engine = None


def get_engine():
    global _engine
    if _engine is None:
        _engine = TicketIntelligence()
    return _engine


class TicketRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000, description="Customer support message")
    top_k: int = Field(default=3, ge=0, le=10)


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": _engine is not None}


@app.post("/predict")
def predict(request: TicketRequest):
    try:
        return get_engine().analyze(request.text, request.top_k)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
