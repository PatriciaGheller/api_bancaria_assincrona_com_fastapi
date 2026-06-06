# API Bancária Assíncrona 💸

Microserviço desenvolvido em **FastAPI** para gerenciar contas correntes e registrar movimentações (depósitos e saques).

---

## 🚀 Instalação

 1. Clonar o repositório

git clone https://github.com/seu-usuario/api-bancaria-assincrona.git
cd api-bancaria-assincrona

2. Instalar dependências com Poetry
poetry install

**O arquivo poetry.lock será gerado automaticamente.**

3. Ativar o ambiente virtual

poetry shell

## ⚙️ Configuração

- Crie um arquivo .env na raiz do projeto com as variáveis de ambiente:

DB_URL=sqlite:///./banco.db
AMBIENTE=desenvolvimento
SECRET_KEY=segredo-banco

## 🗄️ Banco de Dados

- Criar tabelas com Alembic

**alembic upgrade head**

## ▶️ Execução

- Inicie o servidor com Uvicorn:

uvicorn src.main:app --reload

**A API estará disponível em:**

http://127.0.0.1:8000

## 📖 Documentação

- Swagger UI: http://127.0.0.1:8000/docs (127.0.0.1 in Bing)

- Redoc: http://127.0.0.1:8000/redoc (127.0.0.1 in Bing)

## 🔎 Endpoints principais

### Autenticação

- POST /auth/login → Login e geração de token JWT

### Contas

- POST /contas/ → Criar conta corrente

- GET /contas/ → Listar contas

### Movimentações

- POST /movimentacoes/ → Registrar depósito ou saque

- GET /movimentacoes/{conta_id} → Listar movimentações de uma conta

---

## 🧪 Testes

- Execute os testes com Pytest:

**pytest**

## 👩‍💻 Autoria

- Projeto desenvolvido por Patrícia Gheller como desafio de API bancária assíncrona.
