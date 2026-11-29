import pytest

from alvo import how_many_times


# R1 — Contar ocorrências de uma substring em uma string, incluindo sobreposições.

def test_r1_empty_string_returns_zero():
    # Exemplo da docstring: string vazia não contém substring não vazia.
    assert how_many_times('', 'a') == 0


def test_r1_overlapping_single_char_occurrences():
    # Exemplo da docstring: 'aaa' contém 'a' três vezes.
    assert how_many_times('aaa', 'a') == 3


def test_r1_overlapping_two_char_occurrences():
    # Exemplo da docstring: 'aaaa' contém 'aa' três vezes, contando sobreposições
    # (posições 0, 1 e 2).
    assert how_many_times('aaaa', 'aa') == 3


def test_r1_no_occurrence_returns_zero():
    # Substring ausente da string original deve resultar em zero.
    assert how_many_times('abcdef', 'xyz') == 0


def test_r1_non_overlapping_occurrences_counted_with_overlap():
    # 'ababa' contém 'aba' em 0 e em 2 (sobreposição de 'a' central).
    assert how_many_times('ababa', 'aba') == 2


def test_r1_substring_equal_to_string_returns_one():
    # Caso de fronteira: a substring coincide com a string inteira.
    assert how_many_times('abc', 'abc') == 1


def test_r1_substring_longer_than_string_returns_zero():
    # Caso de fronteira: substring maior que a string não pode ocorrer.
    assert how_many_times('ab', 'abc') == 0


def test_r1_single_char_string_matching_returns_one():
    # Caso de fronteira mínimo: string de um caractere igual à substring.
    assert how_many_times('a', 'a') == 1


def test_r1_single_char_string_not_matching_returns_zero():
    # Caso de fronteira mínimo: string de um caractere diferente da substring.
    assert how_many_times('b', 'a') == 0


def test_r1_occurrence_at_start_and_end():
    # Ocorrências nas extremidades da string devem ser contadas.
    assert how_many_times('abcxab', 'ab') == 2


def test_r1_case_sensitive_matching():
    # A comparação é literal: 'A' não corresponde a 'a'.
    assert how_many_times('AaA', 'a') == 1
