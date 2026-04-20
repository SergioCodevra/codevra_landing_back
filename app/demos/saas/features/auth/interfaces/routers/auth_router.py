from fastapi import APIRouter
from app.demos.saas.features.auth.application.services.auth_service import AuthService
from app.demos.saas.features.auth.domain.schemas import LoginRequest, LoginResponse

router = APIRouter()

@router.post("/login", response_model=LoginResponse)
def login(data: LoginRequest):
    return AuthService.login(data.email)