import pytest
from alvo import is_equal_to_sum_even


# R1 — n pode ser escrito como soma de exatamente 4 números pares positivos.
# Implementação atual: retorna True somente se n é par e n >= 8.


# --- Exemplos da docstring ---

def test_r1_exemplo_4_retorna_false():
    assert is_equal_to_sum_even(4) is False


def test_r1_exemplo_6_retorna_false():
    assert is_equal_to_sum_even(6) is False


def test_r1_exemplo_8_retorna_true():
    assert is_equal_to_sum_even(8) is True


# --- Caminho: n%2 == 0 é False (ímpar) -> retorna False ---

@pytest.mark.parametrize("n", [1, 3, 5, 7, 9, 11, 15, 99, -1, -3, -7])
def test_r1_impar_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# --- Caminho: n%2 == 0 é True, mas n >= 8 é False -> retorna False ---

@pytest.mark.parametrize("n", [0, 2, 4, 6, -2, -4, -6, -8, -100])
def test_r1_par_menor_que_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# --- Caminho: n%2 == 0 e n >= 8 -> retorna True ---

@pytest.mark.parametrize("n", [8, 10, 12, 14, 16, 100, 1000, 10**6])
def test_r1_par_maior_ou_igual_8_retorna_true(n):
    assert is_equal_to_sum_even(n) is True


# --- Valores-limite ao redor da fronteira n >= 8 (par) ---

def test_r1_limite_inferior_par_6_false_e_8_true():
    assert is_equal_to_sum_even(6) is False
    assert is_equal_to_sum_even(8) is True


def test_r1_limite_par_7_impar_false_e_8_true():
    # 7 é ímpar e abaixo do limite; 8 é o primeiro par válido
    assert is_equal_to_sum_even(7) is False
    assert is_equal_to_sum_even(8) is True


# --- Valores-limite da paridade (n%2 == 0) ---

def test_r1_limite_paridade_par_vs_impar_acima_do_limite():
    assert is_equal_to_sum_even(9) is False   # ímpar, >= 8
    assert is_equal_to_sum_even(10) is True   # par, >= 8


def test_r1_limite_paridade_negativos():
    assert is_equal_to_sum_even(-9) is False  # ímpar negativo
    assert is_equal_to_sum_even(-8) is False  # par, mas < 8


# --- Entradas de tipo não inteiro (comportamento atual) ---

@pytest.mark.parametrize("n", [8.0, 10.0])
def test_r1_float_par_maior_ou_igual_8_retorna_true(n):
    # float com valor inteiro par: n%2 == 0 e n >= 8
    assert is_equal_to_sum_even(n) is True


@pytest.mark.parametrize("n", [8.5, 9.5, 7.0])
def test_r1_float_nao_inteiro_ou_menor_que_8(n):
    # 8.5 % 2 != 0 -> False; 9.5 % 2 != 0 -> False; 7.0 % 2 == 1.0 -> False
    assert is_equal_to_sum_even(n) is False


def test_r1_bool_true_retorna_false():
    # True == 1 -> ímpar e < 8
    assert is_equal_to_sum_even(True) is False


def test_r1_bool_false_retorna_false():
    # False == 0 -> par, mas < 8
    assert is_equal_to_sum_even(False) is False
