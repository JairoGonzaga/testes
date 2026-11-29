import pytest
from alvo import is_equal_to_sum_even


# R1 — n é soma de exatamente 4 pares positivos <=> n par e n >= 8
# Implementação atual: return n % 2 == 0 and n >= 8


# --- Exemplos da docstring ---

def test_r1_docstring_exemplo_4_retorna_false():
    assert is_equal_to_sum_even(4) is False


def test_r1_docstring_exemplo_6_retorna_false():
    assert is_equal_to_sum_even(6) is False


def test_r1_docstring_exemplo_8_retorna_true():
    assert is_equal_to_sum_even(8) is True


# --- Caminho: n par E n >= 8 (verdadeiro) ---

@pytest.mark.parametrize("n", [8, 10, 12, 14, 100, 1000])
def test_r1_par_e_maior_ou_igual_a_8_retorna_true(n):
    assert is_equal_to_sum_even(n) is True


# --- Caminho: n par MAS n < 8 (falso pela segunda condição) ---

@pytest.mark.parametrize("n", [0, 2, 4, 6, -2, -4, -6, -8])
def test_r1_par_mas_menor_que_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# --- Caminho: n ímpar e n >= 8 (falso pela primeira condição) ---

@pytest.mark.parametrize("n", [9, 11, 13, 101, 1001])
def test_r1_impar_maior_ou_igual_a_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# --- Caminho: n ímpar e n < 8 (falso em ambas as condições) ---

@pytest.mark.parametrize("n", [1, 3, 5, 7, -1, -3, -5, -7])
def test_r1_impar_e_menor_que_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# --- Valores-limite ao redor do limiar 8 ---

def test_r1_limite_7_ímpar_retorna_false():
    assert is_equal_to_sum_even(7) is False


def test_r1_limite_8_exato_retorna_true():
    assert is_equal_to_sum_even(8) is True


def test_r1_limite_9_ímpar_retorna_false():
    assert is_equal_to_sum_even(9) is False


def test_r1_limite_10_par_retorna_true():
    assert is_equal_to_sum_even(10) is True


# --- Limite do par: 6 e 8 ---

def test_r1_limite_6_par_abaixo_do_limiar_retorna_false():
    assert is_equal_to_sum_even(6) is False


# --- Zero e negativos ---

def test_r1_zero_retorna_false():
    assert is_equal_to_sum_even(0) is False


@pytest.mark.parametrize("n", [-1, -2, -7, -8, -10])
def test_r1_negativos_retornam_false(n):
    assert is_equal_to_sum_even(n) is False


# --- Entradas não inteiras ---
# O código não valida tipos: float par >= 8 passa pelo operador %, retorna True.
# Fixa-se o comportamento atual.

def test_r1_float_par_maior_ou_igual_a_8_retorna_true():
    assert is_equal_to_sum_even(8.0) is True


def test_r1_float_impar_retorna_false():
    assert is_equal_to_sum_even(9.0) is False


def test_r1_float_fracionario_retorna_false():
    assert is_equal_to_sum_even(8.5) is False


# --- Entradas inválidas ---
# None não suporta % nem >= em Python 3: deve levantar TypeError.

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        is_equal_to_sum_even(None)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        is_equal_to_sum_even("8")
