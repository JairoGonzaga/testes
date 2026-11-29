import pytest

from alvo import strlen


# R1 — Retorna o comprimento da string fornecida


def test_r1_string_vazia_retorna_zero():
    assert strlen('') == 0


def test_r1_string_abc_retorna_tres():
    assert strlen('abc') == 3


def test_r1_string_com_um_caractere_retorna_um():
    assert strlen('a') == 1


def test_r1_string_com_espacos_conta_espacos():
    assert strlen('a b c') == 5


def test_r1_string_com_caracteres_unicode_conta_caracteres():
    assert strlen('ção') == 3


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('', 0),
        ('a', 1),
        ('abc', 3),
        ('hello world', 11),
    ],
)
def test_r1_parametrizado_comprimentos(entrada, esperado):
    assert strlen(entrada) == esperado
