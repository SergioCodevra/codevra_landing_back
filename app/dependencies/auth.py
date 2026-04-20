from fastapi import Depends, HTTPException
from jose import jwt
from app.infrastructure.config.settings import settings

def get_current_user(token: str):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid token")