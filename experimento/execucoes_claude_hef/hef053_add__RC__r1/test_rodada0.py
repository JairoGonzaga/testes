import pytest

from alvo import add


# R1 — Comportamento descrito na docstring

def test_r1_docstring_exemplo_2_mais_3():
    assert add(2, 3) == 5


def test_r1_docstring_exemplo_5_mais_7():
    assert add(5, 7) == 12


# Caminho único do código: retorno de x + y (sem ramificações)

def test_r1_zero_com_zero():
    assert add(0, 0) == 0


def test_r1_zero_a_esquerda():
    assert add(0, 9) == 9


def test_r1_zero_a_direita():
    assert add(9, 0) == 9


def test_r1_inteiros_positivos_grandes():
    assert add(1000000, 2345678) == 3345678


def test_r1_negativo_mais_positivo():
    assert add(-4, 10) == 6


def test_r1_positivo_mais_negativo():
    assert add(10, -4) == 6


def test_r1_dois_negativos():
    assert add(-3, -8) == -11


def test_r1_resultado_negativo():
    assert add(-7, 2) == -5


def test_r1_cancelamento_para_zero():
    assert add(15, -15) == 0


def test_r1_comutatividade_fixada():
    assert add(4, 11) == add(11, 4) == 15


def test_r1_inteiros_muito_grandes_sem_overflow():
    grande = 10**30
    assert add(grande, grande) == 2 * 10**30


def test_r1_valores_limite_inteiros_64_bits():
    limite = 2**63 - 1
    assert add(limite, 1) == 2**63


def test_r1_booleanos_tratados_como_inteiros():
    # bool é subclasse de int em Python: True + True == 2
    assert add(True, True) == 2


def test_r1_float_resulta_em_float():
    assert add(1.5, 2.25) == 3.75


def test_r1_mistura_int_e_float():
    assert add(2, 0.5) == 2.5


# Entradas inválidas: o código não valida tipos, então a exceção nativa do Python é o comportamento atual

def test_r1_str_com_int_levanta_type_error():
    with pytest.raises(TypeError):
        add("2", 3)


def test_r1_int_com_str_levanta_type_error():
    with pytest.raises(TypeError):
        add(2, "3")


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        add(None, 1)


