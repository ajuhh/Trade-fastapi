import httpx
from bs4 import BeautifulSoup

async def get_sector_news(sector: str) -> str:
    query = f"{sector} sector India market news"
    url = f"https://html.duckduckgo.com/html/?q={query}"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        links = soup.find_all("a", class_="result__a")
        news = "\n".join([link.text for link in links[:5]])
        return news or "No news found."