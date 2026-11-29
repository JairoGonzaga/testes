import pytest
from alvo import is_nested


# R1 — Casos exemplo da docstring (valores esperados fornecidos explicitamente)

def test_r1_nested_simple_returns_true():
    # '[[]]' possui subsequência válida com colchete aninhado
    assert is_nested('[[]]') is True


def test_r1_long_invalid_sequence_returns_false():
    # Muitos fechamentos antes de aberturas: nenhuma subsequência válida aninhada
    assert is_nested('[]]]]]]][[[[[]') is False


def test_r1_sequential_pairs_returns_false():
    # Pares independentes, sem aninhamento
    assert is_nested('[][]') is False


def test_r1_single_pair_returns_false():
    # Um único par não possui colchete aninhado
    assert is_nested('[]') is False


def test_r1_nested_with_sibling_returns_true():
    # '[[][]]' contém um par aninhado dentro de outro par
    assert is_nested('[[][]]') is True


def test_r1_nested_followed_by_open_returns_true():
    # '[[]][[' possui subsequência válida '[[]]' com aninhamento
    assert is_nested('[[]][[') is True


# R1 — Valores-limite e entradas de fronteira

def test_r1_empty_string_returns_false():
    # Sem colchetes, não há subsequência aninhada
    assert is_nested('') is False


def test_r1_only_opening_brackets_returns_false():
    # Apenas aberturas não formam subsequência válida
    assert is_nested('[[[') is False


def test_r1_only_closing_brackets_returns_false():
    # Apenas fechamentos não formam subsequência válida
    assert is_nested(']]]') is False


def test_r1_single_opening_bracket_returns_false():
    assert is_nested('[') is False


def test_r1_single_closing_bracket_returns_false():
    assert is_nested(']') is False


def test_r1_minimal_nested_boundary_returns_true():
    # Menor string que contém colchete aninhado válido
    assert is_nested('[[]]') is True


def test_r1_nested_with_surrounding_noise_returns_true():
    # Aninhamento válido presente como subsequência, cercado de fechamentos iniciais
    assert is_nested(']][[]]') is True


def test_r1_nested_deeper_levels_returns_true():
    # Aninhamento em múltiplos níveis
    assert is_nested('[[[]]]') is True


def test_r1_unbalanced_nested_returns_true():
    # Subsequência válida com aninhamento existe mesmo com colchetes extras
    assert is_nested('[[]]]') is True


def test_r1_closed_before_nested_returns_false():
    # Pares fechados antes de qualquer aninhamento possível
    assert is_nested('[][][]') is False
