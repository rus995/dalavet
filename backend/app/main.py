from fastapi import FastAPI

from app.routers import health, photo, voice

app = FastAPI(
    title="DalaVet API",
    description="AI Operations OS for Livestock Farms in Central Asia",
    version="0.1.0",
)

app.include_router(health.router)
app.include_router(voice.router)
app.include_router(photo.router)
