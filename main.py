from fastapi import FastAPI
from routers.analyze import router as analyze_router

app = FastAPI(title="Trade Opportunities API")
app.include_router(analyze_router)