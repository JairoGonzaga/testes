import pytest

from alvo import how_many_times


# R1 — Contar ocorrências de uma substring na string original, incluindo sobreposições.

def test_r1_empty_string_returns_zero():
    # Exemplo da docstring: string vazia não contém a substring
    assert how_many_times('', 'a') == 0


def test_r1_overlapping_single_char_occurrences():
    # Exemplo da docstring: 'aaa' contém 'a' três vezes
    assert how_many_times('aaa', 'a') == 3


def test_r1_overlapping_two_char_occurrences():
    # Exemplo da docstring: sobreposições são contadas ('aa' em 'aaaa' -> posições 0,1,2)
    assert how_many_times('aaaa', 'aa') == 3


def test_r1_no_occurrence_returns_zero():
    assert how_many_times('abc', 'x') == 0


def test_r1_substring_equal_to_string_returns_one():
    assert how_many_times('abc', 'abc') == 1


def test_r1_substring_longer_than_string_returns_zero():
    assert how_many_times('ab', 'abc') == 0


def test_r1_non_overlapping_occurrences_are_also_counted():
    # Ocorrências separadas também contam
    assert how_many_times('abcabcabc', 'abc') == 3


def test_r1_overlapping_pattern_mixed_text():
    # 'aba' em 'ababa' ocorre nas posições 0 e 2 (sobreposição)
    assert how_many_times('ababa', 'aba') == 2


def test_r1_occurrence_at_start_and_end():
    assert how_many_times('xabcx', 'x') == 2


def test_r1_is_case_sensitive():
    # Comparação literal de caracteres; 'A' não é 'a'
    assert how_many_times('aAaA', 'a') == 2


def test_r1_single_char_string_matching():
    assert how_many_times('a', 'a') == 1


def test_r1_empty_substring_not_defined_by_rules_no_assertion():
    # As regras não definem o resultado para substring vazia; por isso não há asserção aqui.
    pass
