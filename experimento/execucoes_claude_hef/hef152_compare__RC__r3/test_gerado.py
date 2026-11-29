import pytest
from alvo import compare


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_example_1():
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_r1_docstring_example_2():
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


# ---------------------------------------------------------------------------
# R1 - Acerto exato retorna 0 (ramo em que x == y)
# ---------------------------------------------------------------------------

def test_r1_all_correct_guesses_return_zeros():
    assert compare([1, 2, 3], [1, 2, 3]) == [0, 0, 0]


def test_r1_single_correct_guess_returns_zero():
    assert compare([7], [7]) == [0]


def test_r1_zero_equals_zero_returns_zero():
    assert compare([0], [0]) == [0]


def test_r1_negative_equal_values_return_zero():
    assert compare([-5, -1], [-5, -1]) == [0, 0]


# ---------------------------------------------------------------------------
# R1 - Erro e sempre o valor absoluto da diferenca (|x - y|)
# ---------------------------------------------------------------------------

def test_r1_guess_greater_than_score_returns_positive_difference():
    assert compare([1], [5]) == [4]


def test_r1_guess_less_than_score_returns_positive_difference():
    assert compare([5], [1]) == [4]


def test_r1_difference_is_absolute_not_signed():
    # Mesma magnitude nos dois sentidos
    assert compare([3], [8]) == compare([8], [3]) == [5]


def test_r1_difference_of_one_is_one():
    assert compare([10], [11]) == [1]
    assert compare([11], [10]) == [1]


def test_r1_negative_guess_uses_absolute_difference():
    assert compare([1], [-2]) == [3]


def test_r1_negative_score_uses_absolute_difference():
    assert compare([-3], [2]) == [5]


def test_r1_both_negative_uses_absolute_difference():
    assert compare([-2], [-7]) == [5]
    assert compare([-7], [-2]) == [5]


def test_r1_zero_score_with_nonzero_guess():
    assert compare([0], [9]) == [9]


def test_r1_nonzero_score_with_zero_guess():
    assert compare([9], [0]) == [9]


def test_r1_mixed_correct_and_incorrect_guesses():
    assert compare([1, 2, 3, 4], [1, 9, 3, 0]) == [0, 7, 0, 4]


def test_r1_large_values():
    assert compare([1000000], [-1000000]) == [2000000]


# ---------------------------------------------------------------------------
# R1 - Tamanho do resultado igual ao tamanho das entradas
# ---------------------------------------------------------------------------

def test_r1_output_length_matches_input_length():
    game = [1, 2, 3, 4, 5]
    guess = [5, 4, 3, 2, 1]
    assert len(compare(game, guess)) == len(game)


def test_r1_output_is_list():
    assert isinstance(compare([1, 2], [2, 1]), list)


# ---------------------------------------------------------------------------
# R1 - Casos de borda de tamanho (laco vazio / um elemento)
# ---------------------------------------------------------------------------

def test_r1_empty_lists_return_empty_list():
    assert compare([], []) == []


def test_r1_single_element_list_correct():
    assert compare([42], [42]) == [0]


def test_r1_single_element_list_incorrect():
    assert compare([42], [40]) == [2]


# ---------------------------------------------------------------------------
# R1 - Comportamento com listas de tamanhos diferentes (zip trunca)
# ---------------------------------------------------------------------------

def test_r1_game_longer_than_guess_truncates_to_guess_length():
    assert compare([1, 2, 3, 4], [1, 2]) == [0, 0]


def test_r1_guess_longer_than_game_truncates_to_game_length():
    assert compare([1, 2], [1, 2, 3, 4]) == [0, 0]


def test_r1_game_nonempty_guess_empty_returns_empty():
    assert compare([1, 2, 3], []) == []


def test_r1_game_empty_guess_nonempty_returns_empty():
    assert compare([], [1, 2, 3]) == []


# ---------------------------------------------------------------------------
# R1 - Entradas invalidas (comportamento atual do codigo)
# ---------------------------------------------------------------------------

def test_r1_none_game_raises_type_error():
    with pytest.raises(TypeError):
        compare(None, [1, 2])


def test_r1_none_guess_raises_type_error():
    with pytest.raises(TypeError):
        compare([1, 2], None)


def test_r1_non_numeric_element_raises_type_error():
    with pytest.raises(TypeError):
        compare([1, "a"], [1, 2])


def test_r1_non_iterable_game_raises_type_error():
    with pytest.raises(TypeError):
        compare(5, [1, 2])


def test_r1_non_iterable_guess_raises_type_error():
    with pytest.raises(TypeError):
        compare([1, 2], 5)
