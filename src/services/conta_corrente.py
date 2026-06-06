from databases.interfaces import Record
from src.database import database
from src.models.conta_corrente import contas_correntes
from src.schemas.conta_corrente import ContaCorrenteIn

class ContaCorrenteService:
    async def read_all(self, limit: int, skip: int = 0) -> list[Record]:
        query = contas_correntes.select().limit(limit).offset(skip)
        return await database.fetch_all(query)

    async def create(self, conta: ContaCorrenteIn) -> Record:
        command = contas_correntes.insert().values(
            cliente_id=conta.cliente_id,
            saldo=0.0,
            tipo_conta=conta.tipo_conta,
            agencia=conta.agencia
        )
        conta_id = await database.execute(command)

        query = contas_correntes.select().where(contas_correntes.c.id == conta_id)
        return await database.fetch_one(query)
