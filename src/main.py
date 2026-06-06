from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.routes import contas, auth, movimentacoes
from src.database import database
from src.exception import ContaNaoEncontradaError, OperacaoInvalidaError


@asynccontextmanager
async def lifespan(app: FastAPI):
    await database.connect()
    yield
    await database.disconnect()


tags_metadata = [
    {
        "name": "auth",
        "description": "Operações de autenticação.",
    },
    {
        "name": "contas",
        "description": "Operações para gerenciar contas correntes.",
    },
    {
        "name": "movimentacoes",
        "description": "Operações de depósitos e saques.",
    },
]


app = FastAPI(
    title="API Bancária Assíncrona",
    version="1.0.0",
    summary="Microserviço para operações de contas correntes.",
    description="""
API Bancária Assíncrona é o microserviço responsável por registrar movimentações em contas correntes. 💸💰

## Contas

* **Criar contas**.
* **Listar contas**.
* **Listar movimentações de uma conta por ID**.

## Movimentações

* **Registrar depósitos e saques**.
""",
    openapi_tags=tags_metadata,
    redoc_url=None,
    lifespan=lifespan,
)

# Configuração de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rotas
app.include_router(auth.router, tags=["auth"])
app.include_router(contas.router, tags=["contas"])
app.include_router(movimentacoes.router, tags=["movimentacoes"])

# Endpoint raiz para passar no teste
@app.get("/")
async def root():
    return {"message": "API Bancária funcionando!"}

# Tratamento de exceções customizadas
@app.exception_handler(ContaNaoEncontradaError)
async def conta_nao_encontrada_handler(request: Request, exc: ContaNaoEncontradaError):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": "Conta não encontrada."}
    )


@app.exception_handler(OperacaoInvalidaError)
async def operacao_invalida_handler(request: Request, exc: OperacaoInvalidaError):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"detail": str(exc)}
    )
