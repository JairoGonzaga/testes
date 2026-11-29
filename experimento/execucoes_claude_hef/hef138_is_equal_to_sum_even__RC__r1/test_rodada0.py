import pytest
from alvo import is_equal_to_sum_even


# R1 — n pode ser escrito como soma de exatamente 4 números pares positivos.
# Implementação atual: n % 2 == 0 and n >= 8


# ---------- Exemplos da docstring (R1) ----------

def test_r1_exemplo_4_retorna_false():
    assert is_equal_to_sum_even(4) is False


def test_r1_exemplo_6_retorna_false():
    assert is_equal_to_sum_even(6) is False


def test_r1_exemplo_8_retorna_true():
    assert is_equal_to_sum_even(8) is True


# ---------- Caminho: n par e n >= 8 (True) ----------

@pytest.mark.parametrize("n", [8, 10, 12, 100, 1000])
def test_r1_par_maior_ou_igual_a_8_retorna_true(n):
    assert is_equal_to_sum_even(n) is True


# ---------- Caminho: n par e n < 8 (False pelo ramo do 'and') ----------

@pytest.mark.parametrize("n", [0, 2, 4, 6])
def test_r1_par_menor_que_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# ---------- Caminho: n ímpar e n >= 8 (False pelo ramo do 'and') ----------

@pytest.mark.parametrize("n", [9, 11, 13, 99, 1001])
def test_r1_impar_maior_ou_igual_a_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# ---------- Caminho: n ímpar e n < 8 (False) ----------

@pytest.mark.parametrize("n", [1, 3, 5, 7])
def test_r1_impar_menor_que_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# ---------- Valores-limite da comparação n >= 8 ----------

def test_r1_limite_inferior_7_impar_retorna_false():
    assert is_equal_to_sum_even(7) is False


def test_r1_limite_8_retorna_true():
    assert is_equal_to_sum_even(8) is True


def test_r1_limite_9_impar_retorna_false():
    assert is_equal_to_sum_even(9) is False


def test_r1_limite_10_retorna_true():
    assert is_equal_to_sum_even(10) is True


# ---------- Valores-limite da comparação n % 2 == 0 ----------

def test_r1_limite_paridade_zero_menor_que_8_retorna_false():
    assert is_equal_to_sum_even(0) is False


def test_r1_limite_paridade_negativo_par_retorna_false():
    # -8 é par (-8 % 2 == 0), mas -8 < 8
    assert is_equal_to_sum_even(-8) is False


def test_r1_limite_paridade_negativo_impar_retorna_false():
    assert is_equal_to_sum_even(-7) is False


# ---------- Entradas negativas e grandes ----------

@pytest.mark.parametrize("n", [-1, -2, -10, -100])
def test_r1_negativos_retornam_false(n):
    assert is_equal_to_sum_even(n) is False


def test_r1_inteiro_grande_par_retorna_true():
    assert is_equal_to_sum_even(10**12) is True


def test_r1_inteiro_grande_impar_retorna_false():
    assert is_equal_to_sum_even(10**12 + 1) is False


# ---------- Entradas não inteiras ----------
# A implementação atual não valida tipo; o comportamento observado é
# registrado abaixo para detectar mudanças futuras.

def test_r1_float_par_maior_ou_igual_a_8_retorna_true():
    # 8.0 % 2 == 0.0 e 8.0 >= 8
    assert is_equal_to_sum_even(8.0) is True


def test_r1_float_nao_inteiro_par_maior_ou_igual_a_8_retorna_false():
    # 8.5 % 2 == 0.5, portanto != 0
    assert is_equal_to_sum_even(8.5) is False


def test_r1_float_par_menor_que_8_retorna_false():
    assert is_equal_to_sum_even(4.0) is False
