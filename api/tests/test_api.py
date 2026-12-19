"""Testes da integração do modelo com a API e da anonimização."""
import pytest

from app import app
from model.anonimizador import anonimizar


@pytest.fixture
def cliente():
    app.config["TESTING"] = True
    return app.test_client()


def test_classificacao_retorna_especie(cliente):
    resposta = cliente.post("/classificacao", json={
        "ementa": "Requer a realização de audiência pública para debater a preservação de arquivos."})
    assert resposta.status_code == 200
    corpo = resposta.get_json()
    assert corpo["especie"] == "Requerimento"
    assert len(corpo["alternativas"]) == 3


def test_ementa_curta_e_rejeitada(cliente):
    resposta = cliente.post("/classificacao", json={"ementa": "curta"})
    assert resposta.status_code == 422


def test_lista_especies(cliente):
    resposta = cliente.get("/especies")
    assert resposta.status_code == 200
    assert "Parecer" in resposta.get_json()["especies"]


def test_anonimizacao_remove_nome_e_partido():
    texto = "Parecer do Relator, Dep. Marcos Pereira (REPUBLIC-SP), pela aprovação."
    resultado = anonimizar(texto)
    assert "Marcos" not in resultado and "REPUBLIC" not in resultado
    assert resultado == "Parecer do Relator, Dep. [NOME] [PARTIDO-UF], pela aprovação."
