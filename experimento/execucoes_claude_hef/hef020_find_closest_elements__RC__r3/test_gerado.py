import pytest
from alvo import find_closest_elements


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_example_closest_is_2_0_and_2_2():
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_r1_docstring_example_duplicate_values_returns_pair_of_equal():
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


# ---------------------------------------------------------------------------
# R1 - Ordem de retorno: sempre (menor, maior), independente da ordem de entrada
# ---------------------------------------------------------------------------

def test_r1_returns_smaller_first_when_pair_is_in_descending_input_order():
    assert find_closest_elements([2.2, 5.0, 4.0, 3.0, 2.0, 1.0]) == (2.0, 2.2)


def test_r1_returns_smaller_first_when_larger_precedes_smaller_in_input():
    assert find_closest_elements([10.0, 1.0, 1.5]) == (1.0, 1.5)


def test_r1_returns_tuple_type():
    result = find_closest_elements([1.0, 2.0])
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_r1_result_is_always_non_decreasing_order():
    result = find_closest_elements([9.0, 3.0, 7.0, 3.5])
    assert result[0] <= result[1]


# ---------------------------------------------------------------------------
# R1 - Caso mínimo: lista com exatamente dois elementos
# ---------------------------------------------------------------------------

def test_r1_minimum_length_two_elements_returns_them_sorted():
    assert find_closest_elements([5.0, 1.0]) == (1.0, 5.0)


def test_r1_minimum_length_two_elements_already_sorted():
    assert find_closest_elements([1.0, 5.0]) == (1.0, 5.0)


def test_r1_minimum_length_two_equal_elements():
    assert find_closest_elements([3.0, 3.0]) == (3.0, 3.0)


# ---------------------------------------------------------------------------
# R1 - Caminho de inicialização (distance is None): primeiro par encontrado
# ---------------------------------------------------------------------------

def test_r1_first_pair_initializes_distance_and_is_kept_when_only_pair():
    assert find_closest_elements([0.0, 100.0]) == (0.0, 100.0)


# ---------------------------------------------------------------------------
# R1 - Comparação estrita (new_distance < distance): empate mantém o primeiro par
# ---------------------------------------------------------------------------

def test_r1_tie_in_distance_keeps_first_encountered_pair():
    # Pares (1,2) e (3,4) têm distância 1.0; a iteração encontra (1,2) primeiro.
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0]) == (1.0, 2.0)


def test_r1_tie_in_distance_keeps_first_encountered_pair_reversed_input():
    # Com entrada invertida, o primeiro par com distância mínima muda de ordem.
    assert find_closest_elements([4.0, 3.0, 2.0, 1.0]) == (3.0, 4.0)


def test_r1_strictly_smaller_distance_replaces_previous_pair():
    assert find_closest_elements([0.0, 10.0, 10.5]) == (10.0, 10.5)


# ---------------------------------------------------------------------------
# R1 - Exclusão de índice próprio (idx != idx2): elemento não compara consigo mesmo
# ---------------------------------------------------------------------------

def test_r1_single_duplicate_compares_different_indices_only():
    # Com dois elementos iguais, o par deve ser (x, x), provando que idx != idx2 é usado.
    assert find_closest_elements([7.0, 7.0]) == (7.0, 7.0)


def test_r1_element_is_not_compared_to_itself_distance_zero_not_chosen_wrongly():
    # Se o próprio elemento fosse comparado, a distância 0 seria escolhida indevidamente
    # para o par (x, x) de um único elemento; aqui o resultado é o par real mais próximo.
    assert find_closest_elements([1.0, 9.0, 4.0]) == (1.0, 4.0)


# ---------------------------------------------------------------------------
# R1 - Valores negativos, zero e misturados
# ---------------------------------------------------------------------------

def test_r1_negative_numbers():
    assert find_closest_elements([-5.0, -1.0, -4.5]) == (-5.0, -4.5)


def test_r1_zero_and_negative_mixed():
    assert find_closest_elements([-0.1, 0.0, 5.0]) == (-0.1, 0.0)


def test_r1_all_zeros_returns_zero_pair():
    assert find_closest_elements([0.0, 0.0, 0.0]) == (0.0, 0.0)


def test_r1_crosses_zero_boundary():
    assert find_closest_elements([-0.5, 0.5, 10.0]) == (-0.5, 0.5)


# ---------------------------------------------------------------------------
# R1 - Números reais, pequenas diferenças e escala
# ---------------------------------------------------------------------------

def test_r1_small_fractional_difference():
    assert find_closest_elements([1.000001, 1.000002, 2.0]) == (1.000001, 1.000002)


def test_r1_large_magnitude_values():
    assert find_closest_elements([1e12, 1e12 + 1.0, -1e12]) == (1e12, 1e12 + 1.0)


def test_r1_closest_pair_is_not_adjacent_in_input_order():
    assert find_closest_elements([1.0, 50.0, 2.0, 100.0]) == (1.0, 2.0)


def test_r1_closest_pair_at_end_of_list():
    assert find_closest_elements([100.0, 0.0, 50.0, 50.25]) == (50.0, 50.25)


def test_r1_closest_pair_at_start_of_list():
    assert find_closest_elements([0.0, 0.1, 99.0, 50.0]) == (0.0, 0.1)


# ---------------------------------------------------------------------------
# R1 - Inteiros em lista de float (comportamento atual com int)
# ---------------------------------------------------------------------------

def test_r1_integer_inputs_return_ints_in_sorted_order():
    assert find_closest_elements([10, 3, 7, 4]) == (3, 4)


def test_r1_mixed_int_and_float_inputs():
    assert find_closest_elements([1, 2.5, 2.4, 9]) == (2.4, 2.5)


# ---------------------------------------------------------------------------
# R1 - Lista com mais de dois elementos e par mínimo em posições variadas
# ---------------------------------------------------------------------------

def test_r1_longer_list_minimum_pair_identified():
    numbers = [10.0, 20.0, 30.0, 40.0, 50.0, 60.0, 70.0, 80.0, 90.0, 100.0, 65.0, 60.5]
    assert find_closest_elements(numbers) == (60.0, 60.5)


def test_r1_many_identical_values_returns_first_matching_pair():
    assert find_closest_elements([2.0, 2.0, 2.0, 9.0]) == (2.0, 2.0)


def test_r1_unsorted_input_with_duplicates_and_neighbors():
    assert find_closest_elements([5.5, 1.1, 5.5, 3.3]) == (5.5, 5.5)


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual não tratado explicitamente)
# ---------------------------------------------------------------------------

def test_r1_empty_list_returns_none_current_behavior():
    # Código atual não valida tamanho; com lista vazia o laço não executa e retorna None.
    assert find_closest_elements([]) is None


def test_r1_single_element_list_returns_none_current_behavior():
    # Com um único elemento não há par com idx != idx2; retorna None.
    assert find_closest_elements([3.5]) is None


def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        find_closest_elements(None)


def test_r1_non_numeric_element_raises_type_error():
    with pytest.raises(TypeError):
        find_closest_elements([1.0, "a"])
