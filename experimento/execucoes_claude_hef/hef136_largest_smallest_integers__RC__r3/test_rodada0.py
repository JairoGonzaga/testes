import pytest

from alvo import largest_smallest_integers


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_example_mixed_positive_only():
    # Lista sem negativos: 'a' deve ser None; 'b' é o menor positivo (1).
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_r1_docstring_example_empty_list():
    assert largest_smallest_integers([]) == (None, None)


def test_r1_docstring_example_zero_only():
    assert largest_smallest_integers([0]) == (None, None)


# ---------------------------------------------------------------------------
# R1 - Caminhos do código: filtros, max/min e condicionais
# ---------------------------------------------------------------------------

def test_r1_only_negatives_returns_largest_negative_and_none():
    # Caminho: smallest não vazio, largest vazio -> (max(smallest), None).
    assert largest_smallest_integers([-5, -2, -9]) == (-2, None)


def test_r1_negatives_and_positives_returns_both_extremes():
    # Caminho: ambos não vazios.
    assert largest_smallest_integers([-5, 3, -2, 7, 1]) == (-2, 1)


def test_r1_only_positives_returns_none_and_smallest_positive():
    # Caminho: smallest vazio, largest não vazio.
    assert largest_smallest_integers([4, 9, 2]) == (None, 2)


def test_r1_single_negative_returns_it_and_none():
    assert largest_smallest_integers([-7]) == (-7, None)


def test_r1_single_positive_returns_none_and_it():
    assert largest_smallest_integers([7]) == (None, 7)


def test_r1_zero_mixed_with_positives_is_ignored_for_b():
    # 0 não é negativo nem positivo: não deve virar 'b'.
    assert largest_smallest_integers([0, 5, 3]) == (None, 3)


def test_r1_zero_mixed_with_negatives_is_ignored_for_a():
    # 0 não deve virar 'a' mesmo sendo maior que os negativos.
    assert largest_smallest_integers([0, -4, -1]) == (-1, None)


def test_r1_zeros_only_multiple_returns_none_none():
    assert largest_smallest_integers([0, 0, 0]) == (None, None)


# ---------------------------------------------------------------------------
# R1 - Valores-limite de comparação (x < 0 e x > 0)
# ---------------------------------------------------------------------------

def test_r1_boundary_minus_one_is_negative():
    # Limite inferior do lado negativo: -1 entra em 'a'.
    assert largest_smallest_integers([-1]) == (-1, None)


def test_r1_boundary_one_is_positive():
    # Limite inferior do lado positivo: 1 entra em 'b'.
    assert largest_smallest_integers([1]) == (None, 1)


def test_r1_boundary_zero_is_neither_negative_nor_positive():
    # Limite entre os dois lados: 0 não satisfaz x < 0 nem x > 0.
    assert largest_smallest_integers([0]) == (None, None)


def test_r1_boundary_zero_with_neg_one_and_one():
    # Os três valores limite juntos: -1 -> a, 0 ignorado, 1 -> b.
    assert largest_smallest_integers([-1, 0, 1]) == (-1, 1)


# ---------------------------------------------------------------------------
# R1 - Seleção de extremos (max/min) e ordem da entrada
# ---------------------------------------------------------------------------

def test_r1_largest_negative_is_closest_to_zero_not_most_negative():
    # 'a' é o maior dos negativos (mais próximo de zero).
    assert largest_smallest_integers([-100, -3, -50]) == (-3, None)


def test_r1_smallest_positive_is_closest_to_zero():
    # 'b' é o menor dos positivos.
    assert largest_smallest_integers([100, 3, 50]) == (None, 3)


def test_r1_result_independent_of_input_order():
    a = largest_smallest_integers([-5, 3, -2, 7, 1])
    b = largest_smallest_integers([1, 7, -2, 3, -5])
    assert a == b == (-2, 1)


def test_r1_duplicates_do_not_change_result():
    assert largest_smallest_integers([-2, -2, 1, 1, 1]) == (-2, 1)


def test_r1_large_values_negative_and_positive():
    assert largest_smallest_integers([-10**9, 10**9, -1, 1]) == (-1, 1)


# ---------------------------------------------------------------------------
# R1 - Tipos de entrada (comportamento atual com floats e tuplas)
# ---------------------------------------------------------------------------

def test_r1_float_values_are_filtered_and_returned_as_is():
    # Comportamento atual: aceita floats e os devolve sem conversão.
    assert largest_smallest_integers([-0.5, 2.5, -1.5, 0.5]) == (-0.5, 0.5)


def test_r1_float_zero_is_neither_negative_nor_positive():
    assert largest_smallest_integers([0.0, -0.0]) == (None, None)


def test_r1_accepts_tuple_input():
    # A função só itera sobre a entrada: tupla funciona igual a lista.
    assert largest_smallest_integers((-3, 4, -1, 2)) == (-1, 2)




# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual de erro)
# ---------------------------------------------------------------------------

def test_r1_none_input_raises_type_error():
    # filter(None) -> TypeError ao iterar.
    with pytest.raises(TypeError):
        largest_smallest_integers(None)


def test_r1_non_numeric_string_element_raises_type_error():
    # 'a' < 0 em Python 3 gera TypeError na comparação.
    with pytest.raises(TypeError):
        largest_smallest_integers([1, "a", -2])


def test_r1_none_element_raises_type_error():
    # None < 0 gera TypeError na comparação.
    with pytest.raises(TypeError):
        largest_smallest_integers([1, None, -2])


def test_r1_integer_input_raises_type_error():
    # int não é iterável.
    with pytest.raises(TypeError):
        largest_smallest_integers(5)
