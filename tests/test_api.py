import os
os.environ["TRIAGEM_DB"] = ":memory:"

from fastapi.testclient import TestClient
from app.main import app
from app.seguranca import mascarar_pii

client = TestClient(app)


def test_saude():
    assert client.get("/saude").json() == {"status": "ok"}


def test_classifica_cancelamento():
    r = client.post("/mensagens", json={"texto": "Quero cancelar meu plano"})
    assert r.status_code == 201
    assert r.json()["intencao"] == "cancelamento"


def test_classifica_suporte():
    r = client.post("/mensagens", json={"texto": "Erro 500 na API, sistema fora do ar"})
    assert r.json()["intencao"] == "suporte_tecnico"


def test_mascara_pii():
    t = mascarar_pii("Meu CPF 123.456.789-09 e email ana@x.com")
    assert "123.456" not in t and "ana@x.com" not in t


def test_estatisticas_e_filtro():
    client.post("/mensagens", json={"texto": "Quanto custa o plano premium"})
    assert len(client.get("/estatisticas").json()) >= 1
    assert all(m["intencao"] == "vendas"
               for m in client.get("/mensagens?intencao=vendas").json())


def test_validacao():
    assert client.post("/mensagens", json={"texto": "a"}).status_code == 422
