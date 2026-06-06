from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_root_endpoint():
    """
    Testa se o endpoint raiz (/) responde com status 200.
    """
    response = client.get("/")
    assert response.status_code == 200
    # Se o endpoint retornar JSON, podemos validar o conteúdo também:
    # assert response.json() == {"mensagem": "API Bancária Assíncrona ativa"}
