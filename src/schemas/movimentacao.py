from pydantic import BaseModel
from datetime import datetime

class MovimentacaoIn(BaseModel):
    valor: float
    tipo: str   # "deposito" ou "saque"
    descricao: str | None = None

class MovimentacaoOut(BaseModel):
    id: int
    conta_id: int
    valor: float
    tipo: str
    descricao: str | None
    timestamp: datetime

    class Config:
        orm_mode = True
