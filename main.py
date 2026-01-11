from fastapi import FastAPI
from api.routes import router

app = FastAPI(
    title="Multi-Agent AI Interview Simulator",
    description="An AI-powered system that simulates technical interviews using multiple agents.",
    version="0.1.0"
)

app.include_router(router)

@app.get("/")
def root():
    return {"status": "API running successfully"}
