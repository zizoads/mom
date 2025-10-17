import json, os, random
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
from .knowledge_store import SessionLocal, engine

Base = declarative_base()
class Feedback(Base):
    __tablename__ = "feedback"
    id = Column(Integer, primary_key=True)
    user_id = Column(String)
    intervention_id = Column(String)
    engagement_seconds = Column(Integer)
    self_before = Column(Integer)
    self_after = Column(Integer)
    timestamp = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)

TEMPLATES_PATH = os.path.join(os.path.dirname(__file__), "data", "interventions.json")
def load_templates():
    if os.path.exists(TEMPLATES_PATH):
        return json.load(open(TEMPLATES_PATH, encoding="utf-8"))
    return []

TEMPLATES = load_templates()

def match_intervention(query, sources):
    q = query.lower()
    candidates = []
    for t in TEMPLATES:
        for kw in t.get("keywords", []):
            if kw in q:
                candidates.append(t); break
    if not candidates:
        candidates = random.sample(TEMPLATES, min(3,len(TEMPLATES)))
    for c in candidates:
        c["source"] = sources[0]["url"] if sources else ""
    return candidates

def save_feedback(payload):
    session = SessionLocal()
    fb = Feedback(user_id=payload["user_id"], intervention_id=payload["intervention_id"],
                  engagement_seconds=payload["engagement_seconds"],
                  self_before=payload["self_report_before"], self_after=payload["self_report_after"])
    session.add(fb); session.commit(); session.close()