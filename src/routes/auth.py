from fastapi import APIRouter
from src.schemas.auth import LoginIn
from src.core.security import gerar_jwt
from src.schemas.auth import LoginOut

router = APIRouter(prefix="/auth")


@router.post("/login", response_model=LoginOut)
async def login(data: LoginIn):
    return gerar_jwt(cliente_id=data.cliente_id)
