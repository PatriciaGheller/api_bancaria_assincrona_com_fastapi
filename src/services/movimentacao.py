from databases.interfaces import Record
from src.database import database
from src.exceptions import ContaNaoEncontradaError, OperacaoInvalidaError
from src.models.conta_corrente import contas_correntes
from src.models.movimentacao import movimentacoes
from src.schemas.movimentacao import MovimentacaoIn

class MovimentacaoService:
    async def read_all(self, conta_id: int, limit: int, skip: int = 0) -> list[Record]:
        query = movimentacoes.select().where(movimentacoes.c.conta_id == conta_id).limit(limit).offset(skip)
        return await database.fetch_all(query)

    @database.transaction()
    async def create(self, mov: MovimentacaoIn) -> Record:
        query = contas_correntes.select().where(contas_correntes.c.id == mov.conta_id)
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

        query = movimentacoes.select().where(movimentacoes.c.id == mov_id)
        return await database.fetch_one(query)

    async def __atualizar_saldo(self, conta_id: int, saldo: float) -> None:
        command = contas_correntes.update().where(contas_correntes.c.id == conta_id).values(saldo=saldo)
        await database.execute(command)

    async def __registrar_movimentacao(self, mov: MovimentacaoIn) -> int:
        command = movimentacoes.insert().values(
            conta_id=mov.conta_id,
            tipo=mov.tipo,
            valor=mov.valor,
            descricao=mov.descricao
        )
        return await database.execute(command)
