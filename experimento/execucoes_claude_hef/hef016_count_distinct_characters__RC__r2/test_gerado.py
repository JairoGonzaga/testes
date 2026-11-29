"""Testes de regressão para count_distinct_characters.

Fixam o comportamento atual: contagem de caracteres distintos ignorando caixa.
"""
import pytest

from alvo import count_distinct_characters


# R1 — Exemplos da docstring

def test_r1_docstring_example_xyzXYZ_returns_3():
    assert count_distinct_characters('xyzXYZ') == 3


def test_r1_docstring_example_jerry_returns_4():
    assert count_distinct_characters('Jerry') == 4


# R1 — Caminho: string vazia (conjunto vazio)

def test_r1_empty_string_returns_0():
    assert count_distinct_characters('') == 0


# R1 — Caminho: um único caractere

def test_r1_single_lowercase_char_returns_1():
    assert count_distinct_characters('a') == 1


def test_r1_single_uppercase_char_returns_1():
    assert count_distinct_characters('A') == 1


# R1 — Caminho: caracteres repetidos

def test_r1_all_same_char_returns_1():
    assert count_distinct_characters('aaaaaa') == 1


def test_r1_repeated_mixed_case_same_letter_returns_1():
    assert count_distinct_characters('aAaAaA') == 1


# R1 — Caminho: normalização de caixa (lower) — valores-limite de caixa

def test_r1_case_insensitive_pair_returns_1():
    assert count_distinct_characters('aA') == 1


def test_r1_case_insensitive_all_letters_returns_3():
    assert count_distinct_characters('abcABC') == 3


def test_r1_uppercase_only_distinct_returns_expected():
    assert count_distinct_characters('ABC') == 3


def test_r1_lowercase_only_distinct_returns_expected():
    assert count_distinct_characters('abc') == 3


def test_r1_mixed_case_distinct_letters_returns_expected():
    assert count_distinct_characters('AbCdEf') == 6


# R1 — Caminho: caracteres não alfabéticos (dígitos, espaços, pontuação)

def test_r1_digits_are_counted_returns_expected():
    assert count_distinct_characters('12321') == 3


def test_r1_space_is_counted_as_character_returns_expected():
    assert count_distinct_characters('a a') == 2




def test_r1_only_whitespace_returns_expected():
    assert count_distinct_characters('   ') == 1


# R1 — Caminho: caracteres Unicode (lower() aplicado a não ASCII)

def test_r1_unicode_accented_case_folding_returns_expected():
    assert count_distinct_characters('ÁáÉé') == 2


def test_r1_unicode_non_latin_returns_expected():
    assert count_distinct_characters('ΑαΒβ') == 2


def test_r1_emoji_counted_as_distinct_returns_expected():
    assert count_distinct_characters('😀😃😀') == 2


# R1 — Entradas inválidas: o código não valida tipo; a chamada com não-str
# falha por AttributeError ao chamar .lower()

def test_r1_none_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(None)


def test_r1_int_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(123)


def test_r1_list_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        count_distinct_characters(['a', 'b'])
