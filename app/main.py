# app/main.py
from fastapi import FastAPI
from app.routes import uploads

app = FastAPI(
    title="Data Analytics API",
    version="1.0.0"
)

app.include_router(uploads.router, prefix="/upload", tags=["Upload"])

@app.get("/")
async def root():
    return {"message": "API is running 🚀"}