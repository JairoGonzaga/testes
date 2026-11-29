import pytest
from alvo import sort_array


# R1 - Ordenação ascendente quando sum(primeiro, último) é ímpar
def test_r1_ascending_when_first_plus_last_is_odd():
    # 2 + 5 = 7 (ímpar) -> ascendente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


# R1 - Ordenação descendente quando sum(primeiro, último) é par
def test_r1_descending_when_first_plus_last_is_even():
    # 2 + 6 = 8 (par) -> descendente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


# R1 - Array vazio retorna array vazio
def test_r1_empty_array_returns_empty():
    assert sort_array([]) == []


# R1 - Array com um elemento retorna o mesmo elemento
def test_r1_single_element_returns_same_element():
    assert sort_array([5]) == [5]


# R1 - Soma par com primeiro e último iguais (fronteira: elemento único com soma par)
def test_r1_single_element_even_sum_returns_same_element():
    # 4 + 4 = 8 (par) -> descendente, resultado com um único elemento
    assert sort_array([4]) == [4]


# R1 - Fronteira: dois elementos com soma ímpar -> ascendente
def test_r1_two_elements_odd_sum_ascending():
    # 1 + 2 = 3 (ímpar) -> ascendente
    assert sort_array([2, 1]) == [1, 2]


# R1 - Fronteira: dois elementos com soma par -> descendente
def test_r1_two_elements_even_sum_descending():
    # 1 + 3 = 4 (par) -> descendente
    assert sort_array([1, 3]) == [3, 1]


# R1 - Fronteira: soma zero (ambos zeros) é par -> descendente
def test_r1_zero_sum_is_even_descending():
    # 0 + 0 = 0 (par) -> descendente
    assert sort_array([0, 3, 1, 0]) == [3, 1, 0, 0]


# R1 - Array com valores repetidos
def test_r1_handles_duplicate_values_ascending():
    # 1 + 3 = 4 (par) -> descendente
    assert sort_array([1, 2, 2, 1, 3]) == [3, 2, 2, 1, 1]


# R1 - Array não é modificado (note da docstring)
def test_r1_does_not_modify_input_array():
    original = [2, 4, 3, 0, 1, 5]
    snapshot = list(original)
    sort_array(original)
    assert original == snapshot


# R1 - Retorna uma cópia (não o mesmo objeto)
def test_r1_returns_a_copy_not_same_object():
    original = [2, 4, 3, 0, 1, 5]
    result = sort_array(original)
    assert result is not original


# R1 - Resultado contém os mesmos elementos da entrada
def test_r1_result_is_permutation_of_input():
    original = [2, 4, 3, 0, 1, 5, 6]
    result = sort_array(original)
    assert sorted(result) == sorted(original)
