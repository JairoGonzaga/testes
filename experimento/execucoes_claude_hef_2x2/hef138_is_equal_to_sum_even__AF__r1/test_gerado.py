import pytest
from alvo import is_equal_to_sum_even


# R1 — n pode ser escrito como soma de exatamente 4 números pares positivos.
# Menor soma possível: 2+2+2+2 = 8. Logo, todo n < 8 é False.
# Somas de 4 pares positivos são sempre pares e >= 8, então ímpares e n < 8 são False.


def test_r1_exemplo_4_retorna_false():
    assert is_equal_to_sum_even(4) is False


def test_r1_exemplo_6_retorna_false():
    assert is_equal_to_sum_even(6) is False


def test_r1_exemplo_8_retorna_true():
    # 2 + 2 + 2 + 2 = 8
    assert is_equal_to_sum_even(8) is True


def test_r1_fronteira_inferior_7_impar_retorna_false():
    # Ímpar nunca é soma de pares
    assert is_equal_to_sum_even(7) is False


def test_r1_fronteira_logo_abaixo_do_minimo_retorna_false():
    # 7 é o último valor abaixo da menor soma possível (8)
    assert is_equal_to_sum_even(7) is False


def test_r1_fronteira_9_impar_retorna_false():
    assert is_equal_to_sum_even(9) is False


def test_r1_par_maior_que_8_retorna_true():
    # 10 = 2 + 2 + 2 + 4
    assert is_equal_to_sum_even(10) is True


def test_r1_par_grande_retorna_true():
    # 100 = 2 + 2 + 2 + 94
    assert is_equal_to_sum_even(100) is True


def test_r1_impar_grande_retorna_false():
    assert is_equal_to_sum_even(101) is False


def test_r1_zero_retorna_false():
    # Zero não pode ser soma de pares positivos
    assert is_equal_to_sum_even(0) is False


def test_r1_negativo_par_retorna_false():
    # Números negativos não podem ser soma de pares positivos
    assert is_equal_to_sum_even(-8) is False


def test_r1_negativo_impar_retorna_false():
    assert is_equal_to_sum_even(-7) is False


@pytest.mark.parametrize("n", [2, 4, 6])
def test_r1_pares_abaixo_do_minimo_retornam_false(n):
    assert is_equal_to_sum_even(n) is False


@pytest.mark.parametrize("n", [8, 10, 12, 14, 16, 20, 50, 98])
def test_r1_pares_a_partir_de_8_retornam_true(n):
    assert is_equal_to_sum_even(n) is True


@pytest.mark.parametrize("n", [1, 3, 5, 7, 9, 11, 25, 99])
def test_r1_impares_retornam_false(n):
    assert is_equal_to_sum_even(n) is False
