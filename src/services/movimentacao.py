from databases.interfaces import Record
from sqlalchemy import select, update, insert
from src.database import database
from src.exception import ContaNaoEncontradaError, OperacaoInvalidaError
from src.models.conta_corrente import ContaCorrente
from src.models.movimentacao import Movimentacao
from src.schemas.movimentacao import MovimentacaoIn

class MovimentacaoService:
    async def read_all(self, conta_id: int, limit: int, skip: int = 0) -> list[Record]:
        query = select(Movimentacao).where(Movimentacao.conta_id == conta_id).limit(limit).offset(skip)
        return await database.fetch_all(query)

    @database.transaction()
    async def create(self, mov: MovimentacaoIn) -> Record:
        query = select(ContaCorrente).where(ContaCorrente.id == mov.conta_id)
        conta = await database.fetch_one(query)
        if not conta:
            raise ContaNaoEncontradaError

        if mov.tipo == "saque":
            saldo = float(conta.saldo) - mov.valor
            if saldo < 0:
                raise OperacaoInvalidaError("Saldo insuficiente para realizar o saque")
        else:
            saldo = float(conta.saldo) + mov.valor

        # Registrar movimentação
        mov_id = await self.__registrar_movimentacao(mov)
        # Atualizar saldo da conta
        await self.__atualizar_saldo(mov.conta_id, saldo)

        query = select(Movimentacao).where(Movimentacao.id == mov_id)
        return await database.fetch_one(query)

    async def __atualizar_saldo(self, conta_id: int, saldo: float) -> None:
        command = update(ContaCorrente).where(ContaCorrente.id == conta_id).values(saldo=saldo)
        await database.execute(command)

    async def __registrar_movimentacao(self, mov: MovimentacaoIn) -> int:
        command = insert(Movimentacao).values(
            conta_id=mov.conta_id,
            tipo=mov.tipo,
            valor=mov.valor,
            descricao=mov.descricao
        )
        return await database.execute(command)
