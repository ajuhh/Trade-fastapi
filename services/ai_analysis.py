import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

async def analyze_with_gemini(sector: str, news: str) -> str:
    model = genai.GenerativeModel("gemini-pro")
    prompt = f"Analyze the following news for {sector} sector in India:\n{news}\nGive investment and trend insights."
    response = model.generate_content(prompt)
    return response.text