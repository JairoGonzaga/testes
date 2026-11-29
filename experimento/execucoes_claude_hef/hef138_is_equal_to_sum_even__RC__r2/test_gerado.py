import pytest
from alvo import is_equal_to_sum_even


# R1: n pode ser escrito como soma de exatamente 4 pares positivos
# Implementação atual: n % 2 == 0 and n >= 8


# --- Caminho: n par e n >= 8 (retorno True) ---

@pytest.mark.parametrize("n", [8, 10, 12, 100, 1000])
def test_r1_par_e_maior_ou_igual_8_retorna_true(n):
    assert is_equal_to_sum_even(n) is True


# --- Valor-limite: fronteira inferior de n >= 8 (lado verdadeiro) ---

def test_r1_limite_8_par_retorna_true():
    assert is_equal_to_sum_even(8) is True


# --- Valor-limite: fronteira de n >= 8 (lado falso) ---

def test_r1_limite_6_par_retorna_false():
    assert is_equal_to_sum_even(6) is False


def test_r1_limite_7_impar_retorna_false():
    assert is_equal_to_sum_even(7) is False


# --- Caminho: n par e n < 8 (retorno False por n >= 8 falso) ---

@pytest.mark.parametrize("n", [0, 2, 4, 6])
def test_r1_par_menor_que_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# --- Caminho: n ímpar e n >= 8 (retorno False por n % 2 == 0 falso) ---

@pytest.mark.parametrize("n", [9, 11, 13, 101, 1001])
def test_r1_impar_maior_ou_igual_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# --- Caminho: n ímpar e n < 8 (ambas as condições falsas) ---

@pytest.mark.parametrize("n", [1, 3, 5, 7])
def test_r1_impar_menor_que_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# --- Valores-limite e casos de borda adicionais ---

def test_r1_limite_9_impar_retorna_false():
    assert is_equal_to_sum_even(9) is False


def test_r1_limite_10_par_retorna_true():
    assert is_equal_to_sum_even(10) is True


def test_r1_zero_retorna_false():
    assert is_equal_to_sum_even(0) is False


def test_r1_negativo_par_retorna_false():
    assert is_equal_to_sum_even(-2) is False


def test_r1_negativo_impar_retorna_false():
    assert is_equal_to_sum_even(-3) is False


def test_r1_negativo_par_grande_retorna_false():
    assert is_equal_to_sum_even(-8) is False


# --- Entradas de tipo não inteiro (comportamento atual preservado) ---

def test_r1_float_par_maior_ou_igual_8_retorna_true():
    assert is_equal_to_sum_even(8.0) is True


def test_r1_float_impar_retorna_false():
    assert is_equal_to_sum_even(9.0) is False


def test_r1_float_fracionario_retorna_false():
    assert is_equal_to_sum_even(8.5) is False


def test_r1_bool_true_retorna_false():
    # True == 1: 1 % 2 == 1, logo False
    assert is_equal_to_sum_even(True) is False


def test_r1_bool_false_retorna_false():
    # False == 0: 0 % 2 == 0, mas 0 >= 8 é False
    assert is_equal_to_sum_even(False) is False


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        is_equal_to_sum_even(None)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        is_equal_to_sum_even("8")
