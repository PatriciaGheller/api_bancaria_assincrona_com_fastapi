from sqlalchemy import Column, Integer, Float, String, ForeignKey
from sqlalchemy.orm import relationship
from src.database import Base

class ContaCorrente(Base):
    __tablename__ = "contas_correntes"

    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    saldo = Column(Float, default=0.0)
    tipo_conta = Column(String, nullable=False)   # ex: "corrente", "poupança"
    agencia = Column(String, nullable=False)

    cliente = relationship("Cliente", backref="contas")
    movimentacoes = relationship("Movimentacao", backref="conta")
