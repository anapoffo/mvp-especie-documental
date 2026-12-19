"""Métricas usadas para decidir se um modelo pode ser implantado."""
from sklearn.metrics import accuracy_score, f1_score, recall_score


def avaliar(classificador, ementas, especies_reais):
    """Calcula acurácia, F1 macro e a menor revocação entre as espécies."""
    previstas = classificador.prever_lote(ementas)
    revocacoes = recall_score(especies_reais, previstas, average=None,
                              labels=classificador.especies, zero_division=0)
    return {
        "acuracia": accuracy_score(especies_reais, previstas),
        "f1_macro": f1_score(especies_reais, previstas, average="macro"),
        "menor_revocacao": float(min(revocacoes)),
    }
