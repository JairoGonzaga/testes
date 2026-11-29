import pytest

from alvo import strlen


# R1 — Retorna o comprimento da string fornecida


def test_r1_string_vazia_retorna_zero():
    # R1: strlen('') == 0
    assert strlen('') == 0


def test_r1_string_com_tres_caracteres_retorna_tres():
    # R1: strlen('abc') == 3
    assert strlen('abc') == 3


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("a", 1),
        ("ab", 2),
        ("hello", 5),
        ("abcdefghij", 10),
    ],
)
def test_r1_comprimento_de_strings_de_tamanhos_variados(entrada, esperado):
    # R1: o retorno é o comprimento da string fornecida
    assert strlen(entrada) == esperado


def test_r1_espacos_contam_como_caracteres():
    # R1: o comprimento considera todos os caracteres, inclusive espaços
    assert strlen("a b c") == 5
    assert strlen("   ") == 3


def test_r1_caractere_unico_retorna_um():
    # R1: valor-limite, string de tamanho mínimo não vazio
    assert strlen("x") == 1


def test_r1_retorno_e_do_tipo_int():
    # R1: o resultado é um inteiro
    assert isinstance(strlen("abc"), int)
    assert isinstance(strlen(""), int)
