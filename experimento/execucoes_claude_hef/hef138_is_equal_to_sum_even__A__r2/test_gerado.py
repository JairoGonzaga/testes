import pytest
from alvo import is_equal_to_sum_even


# R1 — n pode ser escrito como soma de exatamente 4 números pares positivos.
# Menor soma possível: 2+2+2+2 = 8. Logo, n deve ser par e >= 8.

@pytest.mark.parametrize("n", [4, 6])
def test_r1_menores_que_8_retornam_false(n):
    # Exemplos da docstring: 4 e 6 são menores que a soma mínima (8)
    assert is_equal_to_sum_even(n) is False


def test_r1_oito_retorna_true():
    # Exemplo da docstring: 8 = 2+2+2+2
    assert is_equal_to_sum_even(8) is True


@pytest.mark.parametrize("n", [10, 12, 14, 100])
def test_r1_pares_maiores_ou_iguais_a_8_retornam_true(n):
    # Pares >= 8 podem ser escritos como soma de 4 pares positivos
    assert is_equal_to_sum_even(n) is True


@pytest.mark.parametrize("n", [9, 11, 13, 101])
def test_r1_impares_retornam_false(n):
    # Soma de números pares é sempre par; ímpares não podem ser representados
    assert is_equal_to_sum_even(n) is False


@pytest.mark.parametrize("n", [7, 5, 3])
def test_r1_impares_pequenos_retornam_false(n):
    assert is_equal_to_sum_even(n) is False


@pytest.mark.parametrize("n", [0, 2])
def test_r1_fronteira_inferior_abaixo_do_minimo_retorna_false(n):
    # Valores pares abaixo da soma mínima (8) não podem ser representados
    assert is_equal_to_sum_even(n) is False
