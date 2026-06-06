from pydantic import BaseModel, EmailStr

class ClienteIn(BaseModel):
    nome: str
    email: EmailStr
    senha: str

class ClienteOut(BaseModel):
    id: int
    nome: str
    email: EmailStr

    class Config:
        orm_mode = True
