import pytest
from alvo import sum_product


# R1 - Exemplo da docstring: lista vazia
# Soma vazia deve ser 0 e produto vazio deve ser 1
def test_r1_empty_list_returns_zero_sum_and_one_product():
    assert sum_product([]) == (0, 1)


# R1 - Exemplo da docstring: lista com inteiros positivos
def test_r1_positive_integers_sum_and_product():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


# R1 - Retorno deve ser uma tupla (soma, produto)
def test_r1_returns_tuple_of_sum_and_product():
    result = sum_product([1, 2, 3])
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert result == (6, 6)


# R1 - Lista com um único elemento: soma e produto são o próprio elemento
def test_r1_single_element_list():
    assert sum_product([5]) == (5, 5)


# R1 - Fronteira: zero na lista zera o produto mas não afeta a soma
def test_r1_list_containing_zero_makes_product_zero():
    assert sum_product([0, 3, 4]) == (7, 0)


# R1 - Fronteira: lista apenas com zeros
def test_r1_all_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


# R1 - Inteiros negativos são somados e multiplicados normalmente
def test_r1_negative_integers():
    assert sum_product([-1, -2, -3]) == (-6, -6)


# R1 - Mistura de negativos e positivos (produto de dois negativos é positivo)
def test_r1_mixed_positive_and_negative():
    assert sum_product([-2, 3, -4]) == (-3, 24)


# R1 - Soma e produto de um par simples
def test_r1_two_elements():
    assert sum_product([2, 5]) == (7, 10)


# R1 - Elemento 1 não altera o produto
def test_r1_ones_do_not_change_product():
    assert sum_product([1, 1, 1]) == (3, 1)


# R1 - Lista vazia deve retornar exatamente os valores identidade (0 e 1)
def test_r1_empty_list_identity_values_are_exact():
    total, prod = sum_product([])
    assert total == 0
    assert prod == 1
