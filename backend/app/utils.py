import httpx
from bs4 import BeautifulSoup

async def fetch_html(url: str, timeout=20):
    async with httpx.AsyncClient(timeout=timeout) as client:
        r = await client.get(url, follow_redirects=True)
        r.raise_for_status()
        return r.text

def extract_text_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    for s in soup(["script","style","nav","footer","header"]):
        s.extract()
    text = soup.get_text(separator="\n")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return "\n".join(lines[:20000])