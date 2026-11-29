import pytest
from alvo import is_equal_to_sum_even


# R1 — n deve poder ser escrito como soma de exatamente 4 números pares positivos
# (mínimo possível: 2+2+2+2 = 8)

@pytest.mark.parametrize("n", [4, 6])
def test_r1_menor_que_8_retorna_false(n):
    # Exemplos da docstring: 4 e 6 não podem ser soma de 4 pares positivos
    assert is_equal_to_sum_even(n) is False


def test_r1_exemplo_8_retorna_true():
    # Exemplo da docstring: 8 = 2+2+2+2
    assert is_equal_to_sum_even(8) is True


@pytest.mark.parametrize("n", [10, 12, 14, 16, 100])
def test_r1_pares_maiores_ou_iguais_a_8_retornam_true(n):
    # Pares >= 8 podem ser escritos como soma de 4 pares positivos
    assert is_equal_to_sum_even(n) is True


@pytest.mark.parametrize("n", [9, 11, 13, 15, 101])
def test_r1_impares_retornam_false(n):
    # A soma de 4 números pares é sempre par, logo ímpares nunca são válidos
    assert is_equal_to_sum_even(n) is False


@pytest.mark.parametrize("n", [7, 5, 3])
def test_r1_fronteira_abaixo_do_minimo_impar_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


def test_r1_fronteira_limite_inferior_8_retorna_true():
    # Valor-limite: menor soma possível de 4 pares positivos é 8
    assert is_equal_to_sum_even(8) is True


def test_r1_fronteira_7_retorna_false():
    # Valor-limite: imediatamente abaixo do mínimo (e ímpar)
    assert is_equal_to_sum_even(7) is False
