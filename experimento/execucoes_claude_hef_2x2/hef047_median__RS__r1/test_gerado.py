import pytest
from alvo import median


# R1 - Lista de tamanho ímpar: retorna o elemento do meio após ordenação
def test_r1_odd_length_docstring_example_returns_int():
    result = median([3, 1, 2, 4, 5])
    assert result == 3
    assert isinstance(result, int)


def test_r1_odd_length_single_element():
    result = median([7])
    assert result == 7
    assert isinstance(result, int)


def test_r1_odd_length_three_elements_unsorted():
    assert median([9, 1, 5]) == 5


def test_r1_odd_length_already_sorted():
    assert median([1, 2, 3, 4, 5]) == 3


def test_r1_odd_length_reverse_sorted():
    assert median([5, 4, 3, 2, 1]) == 3


def test_r1_odd_length_with_duplicates():
    assert median([2, 2, 2, 2, 2]) == 2


def test_r1_odd_length_with_negative_values():
    assert median([-5, -1, -3]) == -3


def test_r1_odd_length_returns_original_element_type_float():
    result = median([1.5, 0.5, 2.5])
    assert result == 1.5
    assert isinstance(result, float)


def test_r1_odd_length_mixed_int_float_returns_element_as_is():
    result = median([1, 2.5, 3])
    assert result == 2.5
    assert isinstance(result, float)


def test_r1_odd_length_median_is_middle_index_of_sorted_list():
    # Índice len//2 = 2 para lista de tamanho 5
    assert median([10, 30, 20, 50, 40]) == 30


# R1 - Lista de tamanho par: média dos dois elementos centrais, sempre float
def test_r1_even_length_docstring_example_returns_float():
    result = median([-10, 4, 6, 1000, 10, 20])
    assert result == 15.0
    assert isinstance(result, float)


def test_r1_even_length_two_elements():
    result = median([1, 2])
    assert result == 1.5
    assert isinstance(result, float)


def test_r1_even_length_two_equal_elements():
    result = median([4, 4])
    assert result == 4.0
    assert isinstance(result, float)


def test_r1_even_length_four_elements_unsorted():
    assert median([4, 1, 3, 2]) == 2.5


def test_r1_even_length_already_sorted():
    assert median([1, 2, 3, 4]) == 2.5


def test_r1_even_length_reverse_sorted():
    assert median([4, 3, 2, 1]) == 2.5


def test_r1_even_length_with_duplicates_in_middle():
    assert median([1, 3, 3, 6, 7, 8, 9, 10]) == 4.5


def test_r1_even_length_with_negative_values():
    assert median([-4, -2]) == -3.0


def test_r1_even_length_result_is_average_of_two_middle_elements():
    # Lista ordenada [1, 5, 9, 20], centrais 5 e 9 -> 7.0
    assert median([20, 9, 1, 5]) == 7.0


def test_r1_even_length_integer_average_is_float():
    result = median([2, 4])
    assert result == 3.0
    assert isinstance(result, float)


def test_r1_even_length_float_inputs():
    assert median([1.0, 2.0, 3.0, 4.0]) == 2.5


# R1 - Limites de tamanho: vazio, um, dois elementos
def test_r1_empty_list_raises_index_error():
    # len == 0 -> ramo ímpar? 0 % 2 == 0 -> ramo par -> l[-1] em lista vazia
    with pytest.raises(IndexError):
        median([])


def test_r1_single_element_boundary_odd_branch():
    # Limite inferior do ramo ímpar
    assert median([42]) == 42


def test_r1_two_elements_boundary_even_branch():
    # Limite inferior do ramo par
    assert median([10, 20]) == 15.0


# Limites de paridade: transição entre ímpar e par
def test_r1_parity_boundary_three_then_four_elements():
    assert median([1, 2, 3]) == 2
    assert median([1, 2, 3, 4]) == 2.5


def test_r1_parity_boundary_four_then_five_elements():
    assert median([1, 2, 3, 4]) == 2.5
    assert median([1, 2, 3, 4, 5]) == 3


# Entradas que não são listas ordenáveis
def test_r1_list_with_mixed_types_raises_type_error():
    # sorted() não compara int com str
    with pytest.raises(TypeError):
        median([1, "a", 3])


def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        median(None)


def test_r1_integer_input_raises_type_error():
    with pytest.raises(TypeError):
        median(5)


def test_r1_string_input_is_sorted_by_characters_odd_length():
    # sorted("bca") -> ['a', 'b', 'c'], índice 1 -> 'b'
    assert median("bca") == "b"


def test_r1_string_input_even_length_raises_type_error():
    # ramo par tenta somar str com str e dividir por 2.0 -> TypeError
    with pytest.raises(TypeError):
        median("abcd")


def test_r1_tuple_input_odd_length_returns_middle_element():
    assert median((3, 1, 2)) == 2


def test_r1_tuple_input_even_length_returns_average():
    assert median((4, 1, 3, 2)) == 2.5


def test_r1_input_list_is_not_mutated():
    # sorted() cria nova lista; a original não deve ser alterada
    original = [3, 1, 2]
    median(original)
    assert original == [3, 1, 2]
