import pytest

from alvo import how_many_times


# R1 — Contagem de ocorrências de uma substring na string original,
# considerando ocorrências sobrepostas.


def test_r1_empty_string_returns_zero():
    # Exemplo da docstring: string vazia não contém a substring.
    assert how_many_times('', 'a') == 0


def test_r1_non_overlapping_single_char_occurrences():
    # Exemplo da docstring: 'a' aparece 3 vezes em 'aaa'.
    assert how_many_times('aaa', 'a') == 3


def test_r1_counts_overlapping_occurrences():
    # Exemplo da docstring: 'aa' aparece 3 vezes em 'aaaa' (sobreposição).
    assert how_many_times('aaaa', 'aa') == 3


def test_r1_substring_not_present_returns_zero():
    assert how_many_times('abc', 'x') == 0


def test_r1_substring_longer_than_string_returns_zero():
    assert how_many_times('ab', 'abc') == 0


def test_r1_substring_equal_to_string_returns_one():
    # Valor-limite: a string inteira é a única ocorrência.
    assert how_many_times('abc', 'abc') == 1


def test_r1_single_occurrence_in_middle():
    assert how_many_times('xxabcxx', 'abc') == 1


def test_r1_overlapping_pattern_aba_in_ababa():
    # Sobreposição com padrão não trivial: 'aba' em 'ababa' ocorre em 0 e 2.
    assert how_many_times('ababa', 'aba') == 2


def test_r1_multi_char_non_overlapping_occurrences():
    assert how_many_times('abcabcabc', 'abc') == 3


def test_r1_occurrence_at_start_and_end():
    assert how_many_times('abxxab', 'ab') == 2


def test_r1_full_overlap_chain():
    # 'aaaaa' com 'aaa': ocorrências nas posições 0, 1 e 2.
    assert how_many_times('aaaaa', 'aaa') == 3


@pytest.mark.parametrize(
    "string, substring, expected",
    [
        ('', 'a', 0),
        ('aaa', 'a', 3),
        ('aaaa', 'aa', 3),
    ],
)
def test_r1_docstring_examples_parametrized(string, substring, expected):
    assert how_many_times(string, substring) == expected
