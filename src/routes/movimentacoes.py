from fastapi import APIRouter, Depends, status
from src.schemas.movimentacao import MovimentacaoIn, MovimentacaoOut
from src.core.security import login_required
from src.services.movimentacao import MovimentacaoService

router = APIRouter(prefix="/movimentacoes", dependencies=[Depends(login_required)])

service = MovimentacaoService()


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=MovimentacaoOut)
async def criar_movimentacao(mov: MovimentacaoIn):
    return await service.create(mov)
