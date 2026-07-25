from fastapi import FastAPI

from backend.app.config import settings
from backend.gmail.client.gmail_client import get_gmail_service

app = FastAPI(title=settings.app_name)


@app.get("/")
def home():
    return {
        "app_name": settings.app_name,
        "debug": settings.debug,
    }


@app.get("/gmail/test")
def gmail_test():
    service = get_gmail_service()

    profile = (
        service.users()
        .getProfile(userId="me")
        .execute()
    )

    return profile
