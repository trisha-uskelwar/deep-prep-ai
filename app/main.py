from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="Deep Prep AI",
    description="AI Interview Prep System",
    version="1.0"
)

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Deep Prep AI Backend is running"}