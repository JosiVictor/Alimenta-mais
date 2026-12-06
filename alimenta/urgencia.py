"""Marca as manchetes que indicam urgência alimentar (fome, calamidade, emergência etc.).

A regra é simples e transparente: a manchete é "urgente" se contiver alguma das expressões da lista abaixo
(sem diferenciar maiúsculas, minúsculas e acentos). Não é um modelo de IA: é uma lista de palavras-chave.
A palavra "fome" sozinha não conta (ela aparece em notícias positivas, como "combate à fome"): só expressões que
indicam problema, como "passam fome" ou "aumento da fome". Mesmo assim a regra é aproximada e pode errar.
"""
import re
import unicodedata

import pandas as pd

# Expressões sem acento (o texto é normalizado antes da busca).
EXPRESSOES = [
    "passam fome",
    "passa fome",
    "passar fome",
    "passando fome",
    "aumento da fome",
    "avanco da fome",
    "morrem de fome",
    "sem comida",
    "sem alimentos?",
    "falta de comida",
    "falta de alimentos?",
    "inseguranca alimentar",
    "crise alimentar",
    "desnutricao",
    "calamidade",
    "emergencia",
    "enchentes?",
    "inundac(?:ao|oes)",
    "alagamentos?",
    "deslizamentos?",
    "desabrigad[oa]s?",
    "seca",
    "estiagem",
    "desastres?",
    "tragedia",
]

_REGEX = re.compile(r"\b(?:" + "|".join(EXPRESSOES) + r")\b")


def _normalizar(texto: str) -> str:
    return unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore").decode()


def eh_urgente(titulo: str) -> bool:
    """True se a manchete tiver alguma expressão de urgência."""
    return bool(_REGEX.search(_normalizar(titulo or "")))


def marcar(titulos: pd.Series) -> pd.Series:
    """Série de True/False (uma por manchete), no mesmo índice das manchetes."""
    return titulos.map(eh_urgente).astype(bool)
