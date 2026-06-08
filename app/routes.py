from fastapi import APIRouter
from app.ai_service import generate_flashcards

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "ok"}

@router.get("/generate/flashcards")
def flashcards(topic: str):
    return generate_flashcards(topic)