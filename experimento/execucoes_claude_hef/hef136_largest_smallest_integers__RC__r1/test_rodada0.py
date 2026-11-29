import pytest

from alvo import largest_smallest_integers


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_example_mixed_positive_only():
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_r1_docstring_example_empty_list():
    assert largest_smallest_integers([]) == (None, None)


def test_r1_docstring_example_single_zero():
    assert largest_smallest_integers([0]) == (None, None)


# ---------------------------------------------------------------------------
# R1 - Caminho: lista com negativos e positivos (ambos os ramos "truthy")
# ---------------------------------------------------------------------------

def test_r1_both_negative_and_positive_present():
    assert largest_smallest_integers([-3, -1, 2, 5]) == (-1, 2)


def test_r1_only_negatives_returns_none_for_smallest_positive():
    assert largest_smallest_integers([-5, -2, -9]) == (-2, None)


def test_r1_single_negative_returns_it_as_largest_negative():
    assert largest_smallest_integers([-7]) == (-7, None)


def test_r1_single_positive_returns_it_as_smallest_positive():
    assert largest_smallest_integers([7]) == (None, 7)


# ---------------------------------------------------------------------------
# R1 - Valores-limite de x < 0 e x > 0 (zero e vizinhos imediatos)
# ---------------------------------------------------------------------------

def test_r1_boundary_minus_one_is_negative():
    assert largest_smallest_integers([-1]) == (-1, None)


def test_r1_boundary_plus_one_is_positive():
    assert largest_smallest_integers([1]) == (None, 1)


def test_r1_zero_is_neither_negative_nor_positive_alone_with_negative():
    assert largest_smallest_integers([0, -4]) == (-4, None)


def test_r1_zero_is_neither_negative_nor_positive_alone_with_positive():
    assert largest_smallest_integers([0, 4]) == (None, 4)


def test_r1_zero_between_negative_and_positive_is_ignored():
    assert largest_smallest_integers([-2, 0, 3]) == (-2, 3)


def test_r1_multiple_zeros_are_ignored():
    assert largest_smallest_integers([0, 0, 0]) == (None, None)


def test_r1_zeros_with_negatives_and_positives():
    assert largest_smallest_integers([0, -1, 0, 1, 0]) == (-1, 1)


# ---------------------------------------------------------------------------
# R1 - Seleção de max/min: "a" é o maior dos negativos (mais próximo de zero)
# e "b" é o menor dos positivos (mais próximo de zero)
# ---------------------------------------------------------------------------

def test_r1_largest_negative_is_closest_to_zero_not_most_negative():
    assert largest_smallest_integers([-10, -1, -5]) == (-1, None)


def test_r1_smallest_positive_is_closest_to_zero_not_largest():
    assert largest_smallest_integers([10, 1, 5]) == (None, 1)


def test_r1_order_of_elements_does_not_change_result():
    assert largest_smallest_integers([5, -2, 1, -8, 3]) == (-2, 1)
    assert largest_smallest_integers([-8, 3, 5, 1, -2]) == (-2, 1)


# ---------------------------------------------------------------------------
# R1 - Duplicatas
# ---------------------------------------------------------------------------

def test_r1_duplicate_negatives_return_the_same_value():
    assert largest_smallest_integers([-3, -3, -3]) == (-3, None)


def test_r1_duplicate_positives_return_the_same_value():
    assert largest_smallest_integers([4, 4, 4]) == (None, 4)


def test_r1_duplicates_mixed_signs():
    assert largest_smallest_integers([-2, -2, 6, 6]) == (-2, 6)


# ---------------------------------------------------------------------------
# R1 - Valores extremos e tipos numéricos não inteiros
# ---------------------------------------------------------------------------

def test_r1_large_magnitude_values():
    assert largest_smallest_integers([-10**12, 10**12, -1, 1]) == (-1, 1)


def test_r1_float_negative_and_positive_are_handled_by_comparison():
    assert largest_smallest_integers([-0.5, 0.25, -2.0, 3.5]) == (-0.5, 0.25)


def test_r1_float_zero_is_ignored():
    assert largest_smallest_integers([0.0, -0.0]) == (None, None)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / borda de tipo (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers(None)


def test_r1_non_iterable_input_raises_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers(5)


def test_r1_list_with_non_numeric_element_raises_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers([1, "a", -2])


def test_r1_tuple_input_is_accepted_like_list():
    assert largest_smallest_integers((-4, 0, 9)) == (-4, 9)




def test_r1_return_type_is_tuple_of_length_two():
    result = largest_smallest_integers([1, -1])
    assert isinstance(result, tuple)
    assert len(result) == 2
