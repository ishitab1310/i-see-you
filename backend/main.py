from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes import metrics

app = FastAPI(title="Streaming Analytics Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(metrics.router)

@app.get("/")
def root():
    return {"message": "Streaming Analytics API is running"}