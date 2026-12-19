"""Testes de desempenho do modelo embarcado.

Se o arquivo do modelo for substituído por outro que não atinja os limites
definidos em model/requisitos.py, estes testes falham e a implantação deve ser
interrompida.
"""
from pathlib import Path

import pandas as pd
import pytest
from sklearn.dummy import DummyClassifier

from model import ClassificadorEspecie
from model.avaliador import avaliar
from model.requisitos import (ACURACIA_MINIMA, F1_MACRO_MINIMO,
                              REVOCACAO_MINIMA_POR_ESPECIE, atende_requisitos)

CAMINHO_TESTE = Path(__file__).resolve().parents[1] / "model" / "teste_especie_documental.csv"


@pytest.fixture(scope="module")
def dados_teste():
    return pd.read_csv(CAMINHO_TESTE, sep=";")


@pytest.fixture(scope="module")
def classificador():
    return ClassificadorEspecie()


@pytest.fixture(scope="module")
def metricas(classificador, dados_teste):
    return avaliar(classificador, dados_teste["ementa"], dados_teste["especie"])


def test_acuracia_minima(metricas):
    assert metricas["acuracia"] >= ACURACIA_MINIMA, metricas


def test_f1_macro_minimo(metricas):
    assert metricas["f1_macro"] >= F1_MACRO_MINIMO, metricas


def test_nenhuma_especie_esquecida(metricas):
    assert metricas["menor_revocacao"] >= REVOCACAO_MINIMA_POR_ESPECIE, metricas


def test_modelo_reconhece_todas_as_especies(classificador, dados_teste):
    assert set(classificador.especies) == set(dados_teste["especie"])


def test_modelo_ruim_seria_barrado(dados_teste):
    """Um modelo que sempre chuta a classe mais comum não pode ser implantado."""
    class ModeloIngenuo(ClassificadorEspecie):
        def __init__(self):
            self.pipeline = DummyClassifier(strategy="most_frequent").fit(
                dados_teste["ementa"], dados_teste["especie"])

    metricas_ruins = avaliar(ModeloIngenuo(), dados_teste["ementa"], dados_teste["especie"])
    assert not atende_requisitos(metricas_ruins)


@pytest.mark.parametrize("ementa, especie", [
    ("Solicita ao Ministro de Estado da Saúde informações sobre a compra de vacinas.",
     "Requerimento de Informação"),
    ("Altera a Lei nº 8.069, de 13 de julho de 1990, para dispor sobre a proteção de crianças.",
     "Projeto de Lei"),
    ("Sugere ao Poder Executivo a criação de uma universidade federal no sul do Piauí.",
     "Indicação"),
])
def test_exemplos_tipicos(classificador, ementa, especie):
    assert classificador.prever(ementa) == especie
