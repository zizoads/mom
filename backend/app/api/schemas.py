from pydantic import BaseModel
from typing import Optional

class MoodEntry(BaseModel):
    user_id: str
    text: Optional[str] = None
    self_report: Optional[int] = None

class FeedbackPayload(BaseModel):
    user_id: str
    intervention_id: str
    engagement_seconds: int
    self_report_before: int
    self_report_after: int
    timestamp: str