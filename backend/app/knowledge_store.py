import os, json
from sqlalchemy import create_engine, Column, Integer, String, Text, Float, DateTime, JSON
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
import numpy as np
import faiss

Base = declarative_base()

class Source(Base):
    __tablename__ = "sources"
    id = Column(Integer, primary_key=True)
    url = Column(String, unique=True)
    title = Column(String)
    snippet = Column(Text)
    esi = Column(Float)
    meta = Column(JSON)
    inserted_at = Column(DateTime, default=datetime.utcnow)

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/harmoniya.db")
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(bind=engine)

DIM = 384
INDEX_PATH = "./data/faiss.index"

def encode_text(text):
    # fallback بسيط: متجه عشوائي ثابت
    np.random.seed(hash(text) % 2**32)
    return np.random.randn(DIM)

class KnowledgeStore:
    def __init__(self):
        Base.metadata.create_all(bind=engine)
        self.session = SessionLocal()
        if os.path.exists(INDEX_PATH):
            self.index = faiss.read_index(INDEX_PATH)
        else:
            self.index = faiss.IndexFlatL2(DIM)

    def ingest_source(self, url, text, title=None, meta=None):
        snippet = (text[:1500]+"...") if text else ""
        esi = self._estimate_esi(text)
        src = Source(url=url, title=title or url, snippet=snippet, esi=esi, meta=meta or {})
        self.session.add(src)
        self.session.commit()
        vec = encode_text(snippet).astype("float32")
        self.index.add(np.expand_dims(vec, axis=0))
        faiss.write_index(self.index, INDEX_PATH)

    def _estimate_esi(self, text):
        if not text: return 1.0
        score = min(5.0, max(1.0, len(text)/3000.0 + (1.0 if "who.int" in text.lower() or "acog" in text.lower() else 0)))
        return float(score)

    def semantic_search(self, query, k=5):
        qvec = encode_text(query).astype("float32")
        if self.index.ntotal == 0:
            return []
        D,I = self.index.search(np.expand_dims(qvec, axis=0), k)
        rows = self.session.query(Source).order_by(Source.inserted_at.desc()).limit(k).all()
        return [{"url": r.url, "title": r.title, "snippet": r.snippet, "esi": r.esi} for r in rows]