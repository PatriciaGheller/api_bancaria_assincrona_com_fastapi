from fastapi import APIRouter, Depends, status
from src.schemas.conta_corrente import ContaCorrenteIn
from src.core.security import login_required
from src.services.conta_corrente import ContaCorrenteService
from src.services.movimentacao import MovimentacaoService
from src.schemas.conta_corrente import ContaCorrenteOut
from src.schemas.movimentacao import MovimentacaoOut

router = APIRouter(prefix="/contas", dependencies=[Depends(login_required)])

conta_service = ContaCorrenteService()
mov_service = MovimentacaoService()


@router.get("/", response_model=list[ContaCorrenteOut])
async def listar_contas(limit: int, skip: int = 0):
    return await conta_service.read_all(limit=limit, skip=skip)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=ContaCorrenteOut)
async def criar_conta(conta: ContaCorrenteIn):
    return await conta_service.create(conta)


@router.get("/{id}/movimentacoes", response_model=list[MovimentacaoOut])
async def listar_movimentacoes_conta(id: int, limit: int, skip: int = 0):
    return await mov_service.read_all(conta_id=id, limit=limit, skip=skip)
