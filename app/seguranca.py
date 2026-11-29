"""Mascara dados pessoais (LGPD) antes de salvar a mensagem."""
import re

CPF = re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
TELEFONE = re.compile(r"\(?\d{2}\)?\s?9?\d{4}-?\d{4}")


def mascarar_pii(texto: str) -> str:
    texto = EMAIL.sub("[EMAIL]", texto)
    texto = CPF.sub("[CPF]", texto)
    texto = TELEFONE.sub("[TELEFONE]", texto)
    return texto
