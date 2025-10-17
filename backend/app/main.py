import os, asyncio
from fastapi import FastAPI
from .api.endpoints import router as api_router
from .crawler import Crawler
from .ml_training import TrainingManager
from .fetal_development import FetalDevelopmentService

app = FastAPI(title="Harmoniya Knowledge Engine")
app.include_router(api_router, prefix="/api/v1")

CRAWL_INTERVAL = int(os.getenv("CRAWL_INTERVAL_MIN", "1440"))
crawler = Crawler()
trainer = TrainingManager()
fetal_service = FetalDevelopmentService()

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(crawler.loop_crawl(interval_minutes=CRAWL_INTERVAL))
    asyncio.create_task(trainer.periodic_retrain(loop_minutes=24*60))

@app.get("/health")
def health():
    return {"status":"ok"}