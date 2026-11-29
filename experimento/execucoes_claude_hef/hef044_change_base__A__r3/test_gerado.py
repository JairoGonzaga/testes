import pytest

from alvo import change_base


# R1 — Conversão de base numérica: retorna a representação em string de x na base informada.
# Exemplos da docstring.

def test_r1_docstring_exemplo_8_base_3():
    assert change_base(8, 3) == '22'


def test_r1_docstring_exemplo_8_base_2():
    assert change_base(8, 2) == '1000'


def test_r1_docstring_exemplo_7_base_2():
    assert change_base(7, 2) == '111'


def test_r1_retorna_string():
    assert isinstance(change_base(8, 3), str)


def test_r1_zero_em_qualquer_base():
    assert change_base(0, 2) == '0'
    assert change_base(0, 3) == '0'


def test_r1_numero_menor_que_base_mantem_digito():
    # x < base: representação é o próprio dígito
    assert change_base(2, 3) == '2'
    assert change_base(1, 5) == '1'


def test_r1_x_igual_a_base_resulta_em_10():
    assert change_base(3, 3) == '10'
    assert change_base(2, 2) == '10'


def test_r1_potencias_da_base():
    assert change_base(9, 3) == '100'
    assert change_base(8, 2) == '1000'


def test_r1_base_2_numero_binario_conhecido():
    assert change_base(5, 2) == '101'
    assert change_base(6, 2) == '110'


def test_r1_base_9_maior_base_permitida():
    # base < 10: a maior base válida é 9
    assert change_base(80, 9) == '88'
    assert change_base(9, 9) == '10'


def test_r1_base_mais_baixa_permitida():
    # base mínima razoável para conversão posicional
    assert change_base(4, 2) == '100'
    assert change_base(5, 2) == '101'
