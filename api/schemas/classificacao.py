from typing import List

from pydantic import BaseModel, Field


class ClassificacaoEntradaSchema(BaseModel):
    """Ementa do documento que se deseja classificar."""
    ementa: str = Field(
        ..., min_length=10, max_length=3000,
        examples=["Solicita ao Ministro de Estado da Saúde informações sobre a compra de vacinas."])


class ClassificacaoSaidaSchema(BaseModel):
    """Espécie documental sugerida pelo modelo."""
    especie: str = Field(..., examples=["Requerimento de Informação"])
    alternativas: List[str] = Field(
        ..., examples=[["Requerimento de Informação", "Requerimento", "Indicação"]])


class EspeciesSchema(BaseModel):
    """Espécies documentais que o modelo reconhece."""
    especies: List[str]


class ErroSchema(BaseModel):
    mensagem: str
