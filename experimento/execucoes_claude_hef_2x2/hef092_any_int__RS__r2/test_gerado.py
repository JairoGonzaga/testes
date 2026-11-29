import pytest
from alvo import any_int


# ---------------------------------------------------------------------------
# R1 — Retorna True se um dos números é igual à soma dos outros dois,
#      e todos são inteiros. Caso contrário, retorna False.
# ---------------------------------------------------------------------------

# Exemplos da docstring

def test_r1_exemplo_docstring_5_2_7_true():
    assert any_int(5, 2, 7) is True


def test_r1_exemplo_docstring_3_2_2_false():
    assert any_int(3, 2, 2) is False


def test_r1_exemplo_docstring_3_neg2_1_true():
    assert any_int(3, -2, 1) is True


def test_r1_exemplo_docstring_float_false():
    assert any_int(3.6, -2.2, 2) is False


# Caminho: x + y == z (verdadeiro)

def test_r1_x_mais_y_igual_z_true():
    assert any_int(2, 3, 5) is True


def test_r1_x_mais_y_igual_z_com_zeros_true():
    assert any_int(0, 0, 0) is True


def test_r1_x_mais_y_igual_z_negativos_true():
    assert any_int(-2, -3, -5) is True


def test_r1_x_mais_y_quase_igual_z_false():
    # Limite: soma diferente de z em 1
    assert any_int(2, 3, 6) is False


def test_r1_x_mais_y_quase_igual_z_menos_1_false():
    assert any_int(2, 3, 4) is False


# Caminho: x + z == y (verdadeiro)

def test_r1_x_mais_z_igual_y_true():
    assert any_int(2, 5, 3) is True


def test_r1_x_mais_z_igual_y_negativo_true():
    assert any_int(-1, 4, 3) is True


def test_r1_x_mais_z_quase_igual_y_false():
    assert any_int(2, 6, 3) is False


# Caminho: y + z == x (verdadeiro)

def test_r1_y_mais_z_igual_x_true():
    assert any_int(5, 2, 3) is True


def test_r1_y_mais_z_igual_x_negativo_true():
    assert any_int(-5, -2, -3) is True


def test_r1_y_mais_z_quase_igual_x_false():
    assert any_int(6, 2, 3) is False


# Caminho: nenhuma das igualdades vale (retorno False do if interno)

def test_r1_inteiros_sem_relacao_soma_false():
    assert any_int(1, 1, 1) is False


def test_r1_inteiros_todos_grandes_sem_relacao_false():
    assert any_int(10, 20, 40) is False


# Valores-limite com zero

def test_r1_zero_como_soma_de_dois_inteiros_true():
    # x + y == z com y = -x -> z = 0
    assert any_int(4, -4, 0) is True


def test_r1_zero_sem_relacao_false():
    assert any_int(4, 4, 0) is False


# Inteiros grandes

def test_r1_inteiros_grandes_true():
    assert any_int(10**18, 10**18, 2 * 10**18) is True


def test_r1_inteiros_grandes_false():
    assert any_int(10**18, 10**18, 2 * 10**18 + 1) is False


# Entradas não inteiras -> False (condição isinstance)

def test_r1_primeiro_argumento_float_false():
    # 5.0 é igual a 2 + 3, mas não é int
    assert any_int(5.0, 2, 3) is False


def test_r1_segundo_argumento_float_false():
    assert any_int(2, 3.0, 5) is False


def test_r1_terceiro_argumento_float_false():
    assert any_int(2, 3, 5.0) is False


def test_r1_todos_floats_false():
    assert any_int(2.0, 3.0, 5.0) is False


def test_r1_float_com_parte_fracionaria_false():
    assert any_int(3.6, -2.2, 2) is False


def test_r1_string_false():
    assert any_int("2", 3, 5) is False


def test_r1_none_false():
    assert any_int(None, 3, 5) is False


def test_r1_lista_false():
    assert any_int([2], 3, 5) is False


def test_r1_bool_true_considerado_int_mas_resultado_conforme_codigo():
    # bool é subclasse de int: isinstance(True, int) é True.
    # True + 1 == 2 -> x + y == z com x=True, y=1, z=2
    assert any_int(True, 1, 2) is True


def test_r1_bool_false_como_zero():
    # False == 0; False + 0 == 0
    assert any_int(False, 0, 0) is True


def test_r1_bool_sem_relacao_false():
    assert any_int(True, True, True) is False
