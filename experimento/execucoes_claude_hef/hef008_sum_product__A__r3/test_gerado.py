import pytest
from alvo import sum_product


# R1 — Comportamento descrito na docstring


def test_r1_empty_list_returns_sum_zero_and_product_one():
    # Lista vazia: soma vazia = 0 e produto vazio = 1
    assert sum_product([]) == (0, 1)


def test_r1_example_from_docstring_positive_integers():
    # Exemplo da docstring: soma 1+2+3+4 = 10, produto 1*2*3*4 = 24
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_r1_single_element_returns_element_as_sum_and_product():
    # Com um único elemento, soma e produto são o próprio elemento
    assert sum_product([5]) == (5, 5)


def test_r1_returns_tuple_of_sum_then_product():
    # A ordem do retorno é (soma, produto)
    result = sum_product([2, 3])
    assert isinstance(result, tuple)
    assert result == (5, 6)


def test_r1_negative_integers_are_summed_and_multiplied():
    # Inteiros negativos entram normalmente na soma e no produto
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_r1_mixed_sign_integers():
    # Mistura de positivos e negativos: 3 + (-4) + 5 = 4 ; 3 * (-4) * 5 = -60
    assert sum_product([3, -4, 5]) == (4, -60)


def test_r1_product_is_zero_when_zero_is_present():
    # Qualquer zero na lista torna o produto igual a 0; a soma é normal
    assert sum_product([0, 7, 9]) == (16, 0)


def test_r1_all_zeros():
    # Todos zeros: soma 0 e produto 0
    assert sum_product([0, 0, 0]) == (0, 0)


def test_r1_single_zero():
    # Lista com apenas o zero: soma 0 e produto 0
    assert sum_product([0]) == (0, 0)


def test_r1_single_negative_element():
    # Um único elemento negativo: soma e produto são o próprio valor
    assert sum_product([-7]) == (-7, -7)


def test_r1_repeated_values():
    # Valores repetidos são somados e multiplicados todas as vezes
    assert sum_product([2, 2, 2]) == (6, 8)


def test_r1_large_integers():
    # Inteiros grandes: a aritmética é exata (Python int de precisão arbitrária)
    assert sum_product([10**6, 10**6]) == (2 * 10**6, 10**12)
