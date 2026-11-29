import pytest
from alvo import find_closest_elements


# ---------------------------------------------------------------------------
# R1 — Retorna o par de elementos mais próximos, em ordem (menor, maior),
#      conforme docstring e exemplos.
# ---------------------------------------------------------------------------

def test_r1_docstring_example_pair_with_non_integer_closest():
    result = find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    assert result == (2.0, 2.2)


def test_r1_docstring_example_duplicate_values():
    result = find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    assert result == (2.0, 2.0)


def test_r1_result_is_tuple():
    result = find_closest_elements([1.0, 2.0])
    assert isinstance(result, tuple)


def test_r1_result_has_exactly_two_elements():
    result = find_closest_elements([1.0, 2.0, 3.0])
    assert len(result) == 2


def test_r1_returns_pair_in_ascending_order_when_first_is_larger():
    # Pares vizinhos invertidos na entrada devem sair ordenados
    result = find_closest_elements([5.0, 1.0, 4.9])
    assert result == (4.9, 5.0)


def test_r1_returns_pair_in_ascending_order_when_first_is_smaller():
    result = find_closest_elements([1.0, 5.0, 4.9])
    assert result == (4.9, 5.0)


def test_r1_returned_values_come_from_input():
    numbers = [10.5, -3.2, 7.7, 0.1]
    a, b = find_closest_elements(numbers)
    assert a in numbers
    assert b in numbers


# ---------------------------------------------------------------------------
# Caminho: laço externo/interno e comparação idx != idx2 (ignora mesmo índice)
# ---------------------------------------------------------------------------

def test_r1_same_index_is_not_compared_with_itself():
    # Se o mesmo índice fosse comparado, a distância 0 seria escolhida
    # e o resultado seria (7.0, 7.0). Com [7.0, 100.0] deve ser (7.0, 100.0).
    result = find_closest_elements([7.0, 100.0])
    assert result == (7.0, 100.0)


def test_r1_identical_values_at_different_indices_are_closest():
    result = find_closest_elements([3.0, 9.0, 3.0, 20.0])
    assert result == (3.0, 3.0)


# ---------------------------------------------------------------------------
# Caminho: primeira iteração (distance is None) vs. atualização (new_distance < distance)
# ---------------------------------------------------------------------------

def test_r1_first_pair_is_initial_best_when_no_better_pair_exists():
    # Apenas dois elementos: caminho de inicialização, sem atualização
    result = find_closest_elements([2.5, 9.5])
    assert result == (2.5, 9.5)


def test_r1_later_pair_replaces_initial_when_strictly_closer():
    # Primeiro par encontrado (1,10) tem distância 9; (4,5) tem 1 e deve substituir
    result = find_closest_elements([1.0, 10.0, 4.0, 5.0])
    assert result == (4.0, 5.0)


def test_r1_equal_distance_does_not_replace_earlier_pair_strict_less_than():
    # Comparação é estrita (<): pares com mesma distância 1.0 não substituem
    # o primeiro encontrado. Ordem de varredura: (1,2) é o primeiro com distância 1.0.
    result = find_closest_elements([1.0, 2.0, 3.0])
    assert result == (1.0, 2.0)


def test_r1_equal_distance_later_pair_keeps_first_found_pair():
    result = find_closest_elements([10.0, 20.0, 1.0, 11.0])
    # (10,20) tem distância 10 e é o inicial; depois (10,11)? varredura:
    # i=0:(10,20)=10 inicial; (10,1)=9 melhor; (10,11)=1 melhor;
    # i=1:(20,10)=10,(20,1)=19,(20,11)=9; i=2:(1,10)=9,(1,20)=19,(1,11)=10;
    # i=3:(11,10)=1 (não < 1), ... -> mantém (10,11)
    assert result == (10.0, 11.0)


# ---------------------------------------------------------------------------
# Valores-limite e casos de borda numéricos
# ---------------------------------------------------------------------------

def test_r1_minimum_length_two_elements_returns_them_sorted():
    assert find_closest_elements([8.0, 3.0]) == (3.0, 8.0)


def test_r1_two_identical_elements():
    assert find_closest_elements([4.2, 4.2]) == (4.2, 4.2)


def test_r1_negative_numbers():
    result = find_closest_elements([-10.0, -3.0, -2.9, 5.0])
    assert result == (-3.0, -2.9)


def test_r1_mixed_sign_numbers_across_zero():
    result = find_closest_elements([-0.5, 3.0, 0.4, 10.0])
    assert result == (-0.5, 0.4)


def test_r1_zero_values():
    assert find_closest_elements([0.0, 0.0, 5.0]) == (0.0, 0.0)


def test_r1_very_small_difference():
    result = find_closest_elements([1.0, 1.0000001, 2.0])
    assert result == (1.0, 1.0000001)


def test_r1_very_large_values():
    result = find_closest_elements([1e12, 1e12 + 1.0, 5e12])
    assert result == (1e12, 1e12 + 1.0)


def test_r1_integers_are_accepted_and_returned_as_given():
    result = find_closest_elements([1, 2, 10])
    assert result == (1, 2)


def test_r1_mixed_int_and_float():
    result = find_closest_elements([1, 2.5, 2.6])
    assert result == (2.5, 2.6)


def test_r1_unsorted_input_with_closest_pair_at_end():
    result = find_closest_elements([50.0, 1.0, 99.0, 7.0, 7.5])
    assert result == (7.0, 7.5)


def test_r1_closest_pair_at_start_of_list():
    result = find_closest_elements([1.0, 1.1, 50.0, 90.0])
    assert result == (1.0, 1.1)


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_empty_list_returns_none():
    # Sem pares possíveis, closest_pair permanece None
    assert find_closest_elements([]) is None


def test_r1_single_element_returns_none():
    # Com um único elemento, o laço nunca satisfaz idx != idx2
    assert find_closest_elements([3.0]) is None
