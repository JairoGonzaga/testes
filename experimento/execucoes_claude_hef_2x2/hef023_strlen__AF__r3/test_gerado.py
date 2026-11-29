import pytest

from alvo import strlen


# R1 — Retorna o comprimento da string fornecida

def test_r1_string_vazia_retorna_zero():
    # Exemplo da docstring: strlen('') == 0
    assert strlen('') == 0


def test_r1_string_abc_retorna_tres():
    # Exemplo da docstring: strlen('abc') == 3
    assert strlen('abc') == 3


def test_r1_string_de_um_caractere_retorna_um():
    # Valor-limite: menor comprimento não vazio
    assert strlen('a') == 1


def test_r1_retorna_inteiro():
    # O retorno é do tipo int, conforme a assinatura
    assert isinstance(strlen('abc'), int)


@pytest.mark.parametrize(
    "texto, esperado",
    [
        ("hello", 5),
        ("hello world", 11),
        ("   ", 3),
        ("a" * 100, 100),
    ],
)
def test_r1_comprimento_de_diversas_strings(texto, esperado):
    # Verifica o comprimento de strings com espaços e comprimentos maiores
    assert strlen(texto) == esperado
