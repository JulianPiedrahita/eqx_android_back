from fastapi import Body
from app.services.auth_service import register_user
@router.post("/register")
def register(
    email: str = Body(...),
    password: str = Body(...),
    captcha_token: str = Body(None),
    extra_data: dict = Body(None),
    use_firebase: bool = Body(False)
):
    try:
        user = register_user(email, password, captcha_token, extra_data, use_firebase)
        return {"message": "User registered", "email": email}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
from fastapi import APIRouter, Depends, HTTPException
from app.schemas.auth import LoginRequest, LoginResponse
from app.services.auth_service import authenticate_user

router = APIRouter()

@router.post("/login", response_model=LoginResponse)
def login(request: LoginRequest):
    # Aquí podrías recibir un captcha_token en el request si lo agregas al esquema
    user = authenticate_user(request.email, request.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials or security check failed")
    return LoginResponse(email=user.email, token=user.token)
