import pytest
from typing import List

from alvo import rolling_max


# R1 — Para cada posição i, o resultado é o máximo de numbers[0..i].

def test_r1_docstring_example():
    # Exemplo literal da docstring.
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_empty_list_returns_empty_list():
    # Fronteira: lista vazia não tem elementos, logo o resultado é vazio.
    assert rolling_max([]) == []


def test_r1_single_element_returns_same_element():
    # Fronteira: um único elemento é seu próprio máximo acumulado.
    assert rolling_max([5]) == [5]


def test_r1_strictly_increasing_sequence():
    # Cada novo elemento é o novo máximo.
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_strictly_decreasing_sequence_keeps_first_element():
    # O máximo acumulado nunca diminui; permanece o primeiro valor.
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_constant_sequence():
    # Todos os elementos iguais produzem o mesmo valor em todas as posições.
    assert rolling_max([7, 7, 7, 7]) == [7, 7, 7, 7]


def test_r1_output_has_same_length_as_input():
    # O resultado tem uma entrada por elemento de entrada.
    numbers = [3, 1, 4, 1, 5, 9, 2, 6]
    assert len(rolling_max(numbers)) == len(numbers)


def test_r1_negative_numbers():
    # Valores negativos seguem a mesma regra de máximo acumulado.
    assert rolling_max([-5, -3, -4, -1, -2]) == [-5, -3, -3, -1, -1]


def test_r1_mixed_positive_and_negative():
    assert rolling_max([-1, 0, -2, 3, -4]) == [-1, 0, 0, 3, 3]


def test_r1_zero_values():
    assert rolling_max([0, 0, 0]) == [0, 0, 0]


def test_r1_maximum_appears_later_updates_from_that_point():
    # Antes do maior valor, o acumulado é o anterior; a partir dele, muda.
    assert rolling_max([2, 8, 1, 3]) == [2, 8, 8, 8]


def test_r1_result_is_list_of_integers():
    result = rolling_max([1, 2, 3])
    assert isinstance(result, list)
    assert all(isinstance(x, int) for x in result)


def test_r1_does_not_mutate_input():
    # A função gera uma nova lista; a entrada deve permanecer inalterada.
    numbers = [1, 3, 2]
    original = list(numbers)
    rolling_max(numbers)
    assert numbers == original


def test_r1_large_list():
    # Valores grandes e longa sequência.
    numbers = list(range(1000))
    assert rolling_max(numbers) == numbers
    numbers_desc = list(range(1000, 0, -1))
    assert rolling_max(numbers_desc) == [1000] * 1000
