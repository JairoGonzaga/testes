import pytest

from alvo import change_base


# R1 — Conversão de base numérica, retornando representação em string.
# Exemplos da docstring.

def test_r1_exemplo_docstring_base3():
    # R1: change_base(8, 3) -> '22'
    assert change_base(8, 3) == "22"


def test_r1_exemplo_docstring_base2_de_8():
    # R1: change_base(8, 2) -> '1000'
    assert change_base(8, 2) == "1000"


def test_r1_exemplo_docstring_base2_de_7():
    # R1: change_base(7, 2) -> '111'
    assert change_base(7, 2) == "111"


def test_r1_retorna_string():
    # R1: o retorno é uma representação em string.
    assert isinstance(change_base(8, 3), str)


def test_r1_zero_em_qualquer_base():
    # R1: zero convertido para uma base válida (menor que 10) resulta em '0'.
    assert change_base(0, 2) == "0"
    assert change_base(0, 3) == "0"


def test_r1_base_2_de_1():
    # R1: valor-limite de conversão para base 2 (menor valor não nulo).
    assert change_base(1, 2) == "1"


def test_r1_valor_igual_a_base_resulta_em_10():
    # R1: x igual à base gera '10' (fronteira da representação).
    assert change_base(2, 2) == "10"
    assert change_base(3, 3) == "10"


def test_r1_valor_menor_que_base_resulta_em_um_digito():
    # R1: x menor que a base gera um único dígito igual a x.
    assert change_base(2, 3) == "2"
    assert change_base(5, 9) == "5"


def test_r1_base_9_limite_superior():
    # R1: base menor que 10 — valor-limite superior (base 9).
    assert change_base(8, 9) == "8"
    assert change_base(9, 9) == "10"
