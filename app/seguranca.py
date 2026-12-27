"""Mascara dados pessoais (LGPD) antes de salvar a mensagem."""
import re

CPF = re.compile(r"\b\d{3}[.\s]?\d{3}[.\s]?\d{3}[-\s]?\d{2}\b")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
TELEFONE = re.compile(r"\(?\b\d{2}\)?\s?9?\d{4}-?\d{4}\b")


def cpf_valido(numero: str) -> bool:
    """Confere os dois digitos verificadores do CPF."""
    d = [int(c) for c in numero]
    for n in (9, 10):
        soma = sum(d[i] * (n + 1 - i) for i in range(n))
        if (soma * 10) % 11 % 10 != d[n]:
            return False
    return True


def _trocar_cpf(achado: re.Match) -> str:
    trecho = achado.group()
    # 11 digitos seguidos podem ser celular: so e CPF se os digitos conferirem
    if trecho.isdigit() and not cpf_valido(trecho):
        return trecho
    return "[CPF]"


def mascarar_pii(texto: str) -> str:
    texto = EMAIL.sub("[EMAIL]", texto)
    texto = CPF.sub(_trocar_cpf, texto)
    texto = TELEFONE.sub("[TELEFONE]", texto)
    return texto
