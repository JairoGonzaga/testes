import pytest
from alvo import any_int


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_5_2_7_true():
    # 5 + 2 == 7 (z é a soma de x e y)
    assert any_int(5, 2, 7) is True


def test_r1_exemplo_3_2_2_false():
    # Nenhum número é soma dos outros dois: 3 != 4, 2 != 5, 2 != 1
    assert any_int(3, 2, 2) is False


def test_r1_exemplo_3_neg2_1_true():
    # 3 + (-2) == 1 (z é a soma de x e y, com negativo)
    assert any_int(3, -2, 1) is True


def test_r1_exemplo_floats_false():
    # Entradas não inteiras devem resultar em False mesmo que a soma bata
    assert any_int(3.6, -2.2, 2) is False


# ---------------------------------------------------------------------------
# R1 - Caminho "x == y + z" (primeiro operando é a soma)
# ---------------------------------------------------------------------------

def test_r1_x_igual_soma_de_y_z_true():
    assert any_int(7, 2, 5) is True


def test_r1_x_igual_soma_de_y_z_com_negativos_true():
    assert any_int(-1, -2, 1) is True


# ---------------------------------------------------------------------------
# R1 - Caminho "y == x + z" (segundo operando é a soma)
# ---------------------------------------------------------------------------

def test_r1_y_igual_soma_de_x_z_true():
    assert any_int(2, 7, 5) is True


def test_r1_y_igual_soma_de_x_z_com_negativos_true():
    assert any_int(-2, 1, 3) is True


# ---------------------------------------------------------------------------
# R1 - Nenhuma relação de soma -> False (ramo final do if/return)
# ---------------------------------------------------------------------------

def test_r1_nenhuma_soma_valida_false():
    assert any_int(1, 2, 4) is False


def test_r1_todos_iguais_nao_zero_false():
    # 1 + 1 != 1
    assert any_int(1, 1, 1) is False


# ---------------------------------------------------------------------------
# R1 - Valores-limite da igualdade
# ---------------------------------------------------------------------------

def test_r1_limite_soma_igual_zero_true():
    # 0 == 0 + 0 : todos zero satisfaz x == y + z
    assert any_int(0, 0, 0) is True


def test_r1_limite_soma_um_menos_false():
    # z é uma unidade menor que a soma exata
    assert any_int(5, 2, 6) is False


def test_r1_limite_soma_um_mais_false():
    # z é uma unidade maior que a soma exata
    assert any_int(5, 2, 8) is False


def test_r1_limite_zero_com_inteiros_true():
    # x == y + z com z zero
    assert any_int(4, 4, 0) is True


def test_r1_limite_inteiros_grandes_true():
    big = 10**18
    assert any_int(big, big - 1, 1) is True


def test_r1_limite_inteiros_grandes_false():
    big = 10**18
    assert any_int(big, big - 1, 2) is False


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (tipo não inteiro) -> False
# ---------------------------------------------------------------------------

def test_r1_float_no_primeiro_argumento_false():
    assert any_int(5.0, 2, 3) is False


def test_r1_float_no_segundo_argumento_false():
    assert any_int(3, 2.0, 5) is False


def test_r1_float_no_terceiro_argumento_false():
    assert any_int(3, 2, 5.0) is False


def test_r1_todos_float_com_soma_valida_false():
    assert any_int(1.5, 2.5, 4.0) is False


def test_r1_string_false():
    assert any_int("5", 2, 3) is False
    assert any_int(5, "2", 3) is False
    assert any_int(5, 2, "3") is False


def test_r1_none_false():
    assert any_int(None, 2, 3) is False
    assert any_int(5, None, 3) is False
    assert any_int(5, 2, None) is False


def test_r1_lista_false():
    assert any_int([5], 2, 3) is False


def test_r1_bool_true_tratado_como_int_true():
    # bool é subclasse de int em Python: isinstance(True, int) é True.
    # True + 0 == 1 -> z == 1 satisfaz a regra com z = True (1).
    assert any_int(True, 0, 1) is True


def test_r1_bool_false_tratado_como_int_true():
    # False == 0 e 0 == 0 + 0 -> comportamento atual aceita bool como int.
    assert any_int(False, 0, 0) is True


def test_r1_todos_none_false():
    assert any_int(None, None, None) is False
