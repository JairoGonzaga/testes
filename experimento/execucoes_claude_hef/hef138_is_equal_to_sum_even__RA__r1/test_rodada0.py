import pytest
from alvo import is_equal_to_sum_even


# R1 — n é soma de exatamente 4 pares positivos
# Implementação atual: return n % 2 == 0 and n >= 8


# --- Exemplos da docstring ---

def test_r1_exemplo_4_retorna_false():
    assert is_equal_to_sum_even(4) is False


def test_r1_exemplo_6_retorna_false():
    assert is_equal_to_sum_even(6) is False


def test_r1_exemplo_8_retorna_true():
    assert is_equal_to_sum_even(8) is True


# --- Valores-limite do comparador n >= 8 ---

def test_r1_limite_inferior_par_7_ímpar_retorna_false():
    # 7 é ímpar e está abaixo do limite
    assert is_equal_to_sum_even(7) is False


def test_r1_limite_par_abaixo_do_minimo_2_retorna_false():
    assert is_equal_to_sum_even(2) is False


def test_r1_limite_par_abaixo_do_minimo_0_retorna_false():
    assert is_equal_to_sum_even(0) is False


def test_r1_limite_par_logo_acima_do_minimo_10_retorna_true():
    assert is_equal_to_sum_even(10) is True


def test_r1_limite_par_9_ímpar_logo_acima_retorna_false():
    assert is_equal_to_sum_even(9) is False


# --- Caminho: n par e n >= 8 (ambos verdadeiros) ---

@pytest.mark.parametrize("n", [8, 10, 12, 100, 1000])
def test_r1_par_maior_ou_igual_a_8_retorna_true(n):
    assert is_equal_to_sum_even(n) is True


# --- Caminho: n par e n < 8 (primeiro verdadeiro, segundo falso) ---

@pytest.mark.parametrize("n", [-2, -4, 0, 2, 4, 6])
def test_r1_par_menor_que_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# --- Caminho: n ímpar e n >= 8 (primeiro falso, segundo verdadeiro) ---

@pytest.mark.parametrize("n", [9, 11, 13, 101, 999])
def test_r1_impar_maior_ou_igual_a_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# --- Caminho: n ímpar e n < 8 (ambos falsos) ---

@pytest.mark.parametrize("n", [-3, -1, 1, 3, 5, 7])
def test_r1_impar_menor_que_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# --- Entradas negativas e grandes ---

def test_r1_negativo_par_grande_retorna_false():
    assert is_equal_to_sum_even(-100) is False


def test_r1_negativo_impar_retorna_false():
    assert is_equal_to_sum_even(-7) is False


def test_r1_inteiro_grande_par_retorna_true():
    assert is_equal_to_sum_even(10**12) is True


def test_r1_inteiro_grande_impar_retorna_false():
    assert is_equal_to_sum_even(10**12 + 1) is False


# --- Entradas não inteiras (comportamento atual de Python) ---

def test_r1_float_par_maior_ou_igual_a_8_retorna_true():
    # 8.0 % 2 == 0.0 -> True; 8.0 >= 8 -> True
    assert is_equal_to_sum_even(8.0) is True


def test_r1_float_nao_inteiro_retorna_false():
    # 8.5 % 2 == 0.5 -> False
    assert is_equal_to_sum_even(8.5) is False


def test_r1_float_par_abaixo_do_minimo_retorna_false():
    assert is_equal_to_sum_even(6.0) is False
