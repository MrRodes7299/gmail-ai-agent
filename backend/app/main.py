from fastapi import FastAPI

from backend.app.config import settings

app = FastAPI(title=settings.app_name)


@app.get("/")
def home():
    return {
        "app_name": settings.app_name,
        "debug": settings.debug,
    }