import asyncio, logging
from .knowledge_store import KnowledgeStore
from .utils import fetch_html, extract_text_from_html
from datetime import datetime

logger = logging.getLogger("crawler")
logger.setLevel(logging.INFO)

SEEDS = [
 "https://www.who.int/news-room",
 "https://www.mayoclinic.org",
 "https://www.nhs.uk",
 "https://www.acog.org",
 "https://www.ncbi.nlm.nih.gov/pmc/"
]

class Crawler:
    def __init__(self):
        self.store = KnowledgeStore()

    async def crawl_once(self, urls=None):
        urls = urls or SEEDS
        for url in urls:
            try:
                html = await fetch_html(url)
                text = extract_text_from_html(html)
                meta = {"crawled_at": datetime.utcnow().isoformat()}
                self.store.ingest_source(url, text, title=url, meta=meta)
                logger.info("ingested %s", url)
            except Exception as e:
                logger.exception("crawl failed %s", e)

    async def loop_crawl(self, interval_minutes=1440):
        while True:
            await self.crawl_once()
            await asyncio.sleep(interval_minutes*60)