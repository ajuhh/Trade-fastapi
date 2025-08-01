def generate_markdown(sector: str, news: str, ai_insight: str) -> str:
    return f"""# 📊 Trade Opportunities in {sector.title()}

## 📰 Market News
{news}

## 🤖 AI Insight
{ai_insight}

---

*Generated with real-time data and AI analysis*
"""