import pytest
from alvo import filter_integers


# R1 — Filtrar a lista mantendo apenas inteiros (exemplos da docstring)

def test_r1_example_mixed_strings_float_and_int():
    # Exemplo da docstring: strings e float são descartados, apenas 5 permanece
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_r1_example_only_integers_kept_from_mixed_list():
    # Exemplo da docstring: inteiros são mantidos, string, dict e list são descartados
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_r1_returns_list_type():
    # O retorno é uma lista
    assert isinstance(filter_integers([1, 'a']), list)


def test_r1_empty_list_returns_empty_list():
    # Entrada vazia (valor-limite) produz lista vazia
    assert filter_integers([]) == []


def test_r1_list_without_integers_returns_empty_list():
    # Nenhum inteiro presente: resultado vazio
    assert filter_integers(['a', 3.14, None, {}, []]) == []


def test_r1_list_of_only_integers_is_unchanged():
    # Todos os elementos são inteiros: resultado igual à entrada
    assert filter_integers([1, 2, 3]) == [1, 2, 3]


def test_r1_preserves_order_of_integers():
    # A ordem relativa dos inteiros na entrada é preservada
    assert filter_integers([3, 'x', 1, 2.5, 2]) == [3, 1, 2]


def test_r1_keeps_negative_and_zero_integers():
    # Zero e inteiros negativos também são inteiros e devem ser mantidos
    assert filter_integers([-1, 0, 'a', 7, -10]) == [-1, 0, 7, -10]


def test_r1_keeps_duplicate_integers():
    # Repetições de inteiros são mantidas
    assert filter_integers([4, 4, 'a', 4]) == [4, 4, 4]


def test_r1_bool_values_are_not_integers():
    # Entradas inválidas: booleanos não são tratados como inteiros pela regra
    assert filter_integers([True, False, 1]) == [1]


def test_r1_float_with_integral_value_is_excluded():
    # Entrada inválida: float é descartado mesmo que tenha valor inteiro
    assert filter_integers([1.0, 2.5, 3]) == [3]


def test_r1_does_not_modify_input_list():
    # A lista de entrada não deve ser alterada
    values = ['a', 1, 2.0, 3]
    filter_integers(values)
    assert values == ['a', 1, 2.0, 3]
