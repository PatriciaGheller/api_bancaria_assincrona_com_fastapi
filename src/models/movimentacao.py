from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime, func
from src.database import Base

class Movimentacao(Base):
    __tablename__ = "movimentacoes"

    id = Column(Integer, primary_key=True, index=True)
    conta_id = Column(Integer, ForeignKey("contas_correntes.id"))
    valor = Column(Float, nullable=False)
    tipo = Column(String, nullable=False)   # "deposito" ou "saque"
    descricao = Column(String, nullable=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
