from pydantic import BaseModel

class LoginIn(BaseModel):
    cliente_id: int
    senha: str

class LoginOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
