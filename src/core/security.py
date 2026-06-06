import time
from typing import Annotated
from uuid import uuid4

import jwt
from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPBearer
from pydantic import BaseModel

SECRET_KEY = "segredo-banco"
ALGORITHM = "HS256"


class TokenAcesso(BaseModel):
    emissor: str
    cliente_id: int
    audiencia: str
    expira: float
    emitido_em: float
    valido_a_partir: float
    identificador: str


class JWTToken(BaseModel):
    access_token: TokenAcesso


def gerar_jwt(cliente_id: int) -> dict[str, str]:
    agora = time.time()
    payload = {
        "iss": "api-banco.com.br",
        "sub": cliente_id,
        "aud": "api-banco",
        "exp": agora + (60 * 30),  # 30 minutos
        "iat": agora,
        "nbf": agora,
        "jti": uuid4().hex,
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token}


async def validar_jwt(token: str) -> JWTToken | None:
    try:
        decoded_token = jwt.decode(token, SECRET_KEY, audience="api-banco", algorithms=[ALGORITHM])
        _token = JWTToken.model_validate({"access_token": decoded_token})
        return _token if _token.access_token.expira >= time.time() else None
    except Exception:
        return None


class JWTBearer(HTTPBearer):
    def __init__(self, auto_error: bool = True):
        super().__init__(auto_error=auto_error)

    async def __call__(self, request: Request) -> JWTToken:
        authorization = request.headers.get("Authorization", "")
        scheme, _, credentials = authorization.partition(" ")

        if credentials:
            if scheme != "Bearer":
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Esquema de autenticação inválido.",
                )

            payload = await validar_jwt(credentials)
            if not payload:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Token inválido ou expirado.",
                )
            return payload
        else:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Código de autorização ausente.",
            )


async def obter_cliente_atual(
    token: Annotated[JWTToken, Depends(JWTBearer())],
) -> dict[str, int]:
    return {"cliente_id": token.access_token.cliente_id}


def login_required(cliente_atual: Annotated[dict[str, int], Depends(obter_cliente_atual)]):
    if not cliente_atual:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Acesso negado")
    return cliente_atual
