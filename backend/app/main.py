from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from modelink.backend.app.routes import upload
from modelink.backend.app.routes import models

app = FastAPI(title="Modelink API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router, prefix="/api")
app.include_router(models.router, prefix="/api")