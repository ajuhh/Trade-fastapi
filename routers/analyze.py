from fastapi import APIRouter, Depends, HTTPException
from auth.auth import verify_token
import google.generativeai as genai
import os
from middleware.rate_limiter import rate_limiter
from services.scraper import get_sector_news
from services.ai_analysis import analyze_with_gemini
from services.markdown_generator import generate_markdown
router = APIRouter()
@router.get("/analyze/{sector}", dependencies=[Depends(verify_token), Depends(rate_limiter)])
async def analyze_sector(sector: str):
    try:
        news = await get_sector_news(sector)
        analysis = await analyze_with_gemini(sector, news)
        markdown = generate_markdown(sector, news, analysis)
        return {"report": markdown}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
genai.configure(api_key=os.getenv("GEMINI_API_KEY")) 
async def analyze_with_gemini(sector: str, news: list[str]) -> str:
    try:
        model = genai.GenerativeModel(model_name="models/gemini-1.5-pro")  
        prompt = (
            f"Analyze the following recent news articles related to the {sector} sector. "
            f"Summarize trends, risks, and possible trade opportunities.\n\n"
            + "\n\n".join(news)
        )
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Gemini API Error: {str(e)}"
