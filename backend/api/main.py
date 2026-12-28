from fastapi import FastAPI

from backend.config import (
    APP_NAME,
    APP_VERSION,
    APP_DESCRIPTION
)

from backend.services.app_service import get_app_info


# Create FastAPI application
app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description=APP_DESCRIPTION
)


# Home API
@app.get("/")
def home():

    return {
        "message": "Welcome to Voyage Analytics API",
        "status": "Running"
    }


# Application information API
@app.get("/app-info")
def app_info():

    return get_app_info()