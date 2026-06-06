from pydantic import BaseModel

class ContaCorrenteIn(BaseModel):
    tipo_conta: str
    agencia: str

class ContaCorrenteOut(BaseModel):
    id: int
    cliente_id: int
    saldo: float
    tipo_conta: str
    agencia: str

    class Config:
        orm_mode = True
