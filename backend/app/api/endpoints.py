from fastapi import APIRouter, Body
from ..knowledge_store import KnowledgeStore
from ..api.schemas import MoodEntry, FeedbackPayload
from ..models import match_intervention, save_feedback
from ..fetal_development import FetalDevelopmentService
import os

router = APIRouter()
store = KnowledgeStore()
fetal = FetalDevelopmentService()

@router.post("/analyze/mood")
async def analyze_mood(entry: MoodEntry):
    q = entry.text or "pregnancy mood"
    sources = store.semantic_search(q, k=5)
    recs = match_intervention(q, sources)
    return {"recommendations": recs, "sources": sources}

@router.get("/fetal/development/{week}")
def fetal_info(week:int):
    info = fetal.get_week(week)
    return {"week": week, "info": info}

@router.post("/fetal/response")
def fetal_response(entry: MoodEntry):
    text = entry.text or ""
    mood = "neutral"
    if "قلق" in text or "خوف" in text:
        mood = "anxious"
    elif "فرح" in text or "سعادة" in text:
        mood = "happy"
    elif "حزن" in text:
        mood = "sad"
    resp = fetal.respond_to_mood(mood)
    return {"mood_label": mood, **resp}

@router.post("/feedback")
def feedback(payload: FeedbackPayload = Body(...)):
    save_feedback(payload.dict())
    return {"status":"saved"}