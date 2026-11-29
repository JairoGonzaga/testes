import pytest
from alvo import sum_product


# R1 — Lista vazia: soma deve ser 0 e produto deve ser 1
def test_r1_empty_list_returns_zero_sum_and_one_product():
    assert sum_product([]) == (0, 1)


# R1 — Exemplo da docstring
def test_r1_docstring_example_1_2_3_4():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


# R1 — Um único elemento: soma e produto são o próprio elemento
def test_r1_single_positive_element():
    assert sum_product([5]) == (5, 5)


# R1 — Um único elemento zero
def test_r1_single_zero_element():
    assert sum_product([0]) == (0, 0)


# R1 — Lista contendo zero: produto deve ser 0, soma permanece a soma normal
def test_r1_list_containing_zero_has_zero_product():
    assert sum_product([3, 0, 4]) == (7, 0)


# R1 — Números negativos: soma e produto seguem a aritmética com sinal
def test_r1_negative_numbers():
    assert sum_product([-1, -2, -3]) == (-6, -6)


# R1 — Número par de negativos resulta em produto positivo
def test_r1_even_count_of_negatives_gives_positive_product():
    assert sum_product([-2, -3]) == (-5, 6)


# R1 — Mistura de positivos e negativos
def test_r1_mixed_positive_and_negative():
    assert sum_product([-1, 2, -3, 4]) == (2, 24)


# R1 — Soma e produto que se cancelam em sinal (soma zero)
def test_r1_sum_can_be_zero_with_nonzero_product():
    assert sum_product([1, -1]) == (0, -1)


# R1 — Valores grandes: a aritmética deve ser exata para inteiros
def test_r1_large_integers():
    assert sum_product([1000000, 1000000]) == (2000000, 1000000000000)


# R1 — Retorno é uma tupla de dois inteiros
def test_r1_returns_tuple_of_two_ints():
    result = sum_product([1, 2])
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert all(isinstance(x, int) for x in result)


# R1 — Ordem dos elementos não altera o resultado (soma e produto são comutativos)
def test_r1_order_does_not_change_result():
    assert sum_product([4, 1, 3, 2]) == sum_product([1, 2, 3, 4]) == (10, 24)
