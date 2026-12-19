"""Carga do modelo embarcado e predição da espécie documental."""
from pathlib import Path

import joblib
import numpy as np

from model.anonimizador import anonimizar

PASTA_MODELO = Path(__file__).resolve().parent
CAMINHO_MODELO = PASTA_MODELO / "modelo_especie_documental.pkl"


class ClassificadorEspecie:
    """Envolve o pipeline exportado pelo notebook (TF-IDF + escala + SVM)."""

    def __init__(self, caminho=CAMINHO_MODELO):
        self.pipeline = joblib.load(caminho)

    @property
    def especies(self):
        return list(self.pipeline.classes_)

    @staticmethod
    def preparar(ementa: str) -> str:
        """Aplica a mesma limpeza e anonimização usadas no treino."""
        return anonimizar(" ".join(ementa.split()))

    def prever(self, ementa: str) -> str:
        return self.prever_lote([ementa])[0]

    def prever_lote(self, ementas):
        return list(self.pipeline.predict([self.preparar(e) for e in ementas]))

    def ranking(self, ementa: str, quantidade: int = 3):
        """Devolve as espécies mais prováveis, da mais para a menos indicada."""
        pontuacoes = self.pipeline.decision_function([self.preparar(ementa)])[0]
        ordem = np.argsort(pontuacoes)[::-1][:quantidade]
        return [self.pipeline.classes_[i] for i in ordem]
