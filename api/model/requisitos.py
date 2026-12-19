"""Requisitos mínimos de desempenho para um modelo ser implantado.

Os limites foram definidos a partir dos resultados do notebook (SVM com
F1 macro em torno de 0,93) deixando uma margem de segurança. A menor revocação
garante que nenhuma espécie documental seja praticamente ignorada pelo modelo.
"""
ACURACIA_MINIMA = 0.90
F1_MACRO_MINIMO = 0.90
REVOCACAO_MINIMA_POR_ESPECIE = 0.70


def atende_requisitos(metricas: dict) -> bool:
    return (metricas["acuracia"] >= ACURACIA_MINIMA
            and metricas["f1_macro"] >= F1_MACRO_MINIMO
            and metricas["menor_revocacao"] >= REVOCACAO_MINIMA_POR_ESPECIE)
