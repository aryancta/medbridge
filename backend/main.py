from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .db import init_db
from .routers import upload, analyze, briefing, qa, share, samples, history

# Initialize DB at import time so startup is deterministic across entrypoints
# (uvicorn, TestClient, gunicorn, etc.)
init_db()

app = FastAPI(title="MedBridge API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/api/health")
def health():
    return {"ok": True, "service": "medbridge-api"}


app.include_router(upload.router)
app.include_router(analyze.router)
app.include_router(briefing.router)
app.include_router(qa.router)
app.include_router(share.router)
app.include_router(samples.router)
app.include_router(history.router)
