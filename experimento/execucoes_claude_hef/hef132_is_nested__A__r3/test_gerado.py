import pytest

from alvo import is_nested


# R1 — Exemplos da docstring (casos canônicos)

def test_r1_nested_simple_brackets_return_true():
    # Exemplo: '[[]]' contém um par aninhado válido
    assert is_nested('[[]]') is True


def test_r1_nested_with_extra_closing_and_opening_return_false():
    # Exemplo: sequência inválida com fechamentos excedentes e sem subsequência aninhada válida
    assert is_nested('[]]]]]]][[[[[]') is False


def test_r1_sequential_pairs_not_nested_return_false():
    # Exemplo: pares adjacentes, sem aninhamento
    assert is_nested('[][]') is False


def test_r1_single_pair_return_false():
    # Exemplo: um único par não possui nenhum colchete aninhado
    assert is_nested('[]') is False


def test_r1_nested_inside_with_sibling_return_true():
    # Exemplo: '[[][]]' tem um par aninhado dentro de outro
    assert is_nested('[[][]]') is True


def test_r1_nested_subsequence_followed_by_open_brackets_return_true():
    # Exemplo: '[[]][[' possui a subsequência '[[]]' aninhada válida
    assert is_nested('[[]][[') is True


# R1 — Valores-limite e entradas degeneradas

def test_r1_empty_string_return_false():
    # String vazia não contém subsequência aninhada
    assert is_nested('') is False


def test_r1_only_opening_brackets_return_false():
    # Apenas aberturas não formam subsequência válida com aninhamento
    assert is_nested('[[[[') is False


def test_r1_only_closing_brackets_return_false():
    # Apenas fechamentos não formam subsequência válida
    assert is_nested(']]]]') is False


def test_r1_single_opening_bracket_return_false():
    assert is_nested('[') is False


def test_r1_single_closing_bracket_return_false():
    assert is_nested(']') is False


def test_r1_minimal_nested_pair_return_true():
    # Menor caso em que há aninhamento: dois pares, um dentro do outro
    assert is_nested('[[]]') is True


def test_r1_nested_deeply_return_true():
    # Aninhamento de profundidade maior que dois
    assert is_nested('[[[]]]') is True


def test_r1_nested_after_unmatched_prefix_return_true():
    # Subsequência válida aninhada existe mesmo com colchetes excedentes antes
    assert is_nested(']][[]]') is True


@pytest.mark.parametrize("entrada", [
    '[][]',
    '[]',
    '[][][]',
])
def test_r1_non_nested_sequences_return_false(entrada):
    assert is_nested(entrada) is False
