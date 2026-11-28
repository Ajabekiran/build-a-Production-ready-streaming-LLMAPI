from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader
from src.config import settings

#read API kEy
api_key_header = APIKeyHeader(
    name= "X-Api-Key",
    auto_error=False
)

def verify_api_key(api_key: str | None = Depends(api_key_header)):
    """very simple API key authetication"""
    if api_key  != settings.api_key:
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing APi key"
        )

    return api_key