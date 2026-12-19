"""Pseudonimização de dados pessoais nas ementas (mesma regra usada no notebook)."""
import re

_TRATAMENTO = r"(?:Dep(?:utad[oa])?|Sen(?:ador[a]?)?|Relator[a]?)\.?"
_NOME = r"[A-ZÁÉÍÓÚÂÊÔÃÕÇ][^\s,;()]*(?:\s+(?:d[aeo]s?\s+)?[A-ZÁÉÍÓÚÂÊÔÃÕÇ][^\s,;()]*)*"
PADRAO_NOME = re.compile(rf"\b({_TRATAMENTO})\s+{_NOME}")
PADRAO_PARTIDO = re.compile(r"\(\s*[A-Za-zÀ-ÿ]+(?:\s+[A-Za-zÀ-ÿ]+)*\s*[-/]\s*[A-Z]{2}\s*\)")


def anonimizar(texto: str) -> str:
    """Troca nomes de parlamentares e partido/UF por marcadores genéricos."""
    texto = PADRAO_NOME.sub(r"\1 [NOME]", texto)
    return PADRAO_PARTIDO.sub("[PARTIDO-UF]", texto)
