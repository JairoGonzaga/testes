import pytest

from alvo import remove_vowels


# R1 — remove vogais (a, e, i, o, u), maiúsculas ou minúsculas, mantendo os demais caracteres.

def test_r1_empty_string_returns_empty():
    assert remove_vowels('') == ''


def test_r1_newline_is_preserved():
    assert remove_vowels("abcdef\nghijklm") == 'bcdf\nghjklm'


def test_r1_basic_removal_of_lowercase_vowels():
    assert remove_vowels('abcdef') == 'bcdf'


def test_r1_only_vowels_returns_empty():
    assert remove_vowels('aaaaa') == ''


def test_r1_mixed_case_vowels_removed_and_consonants_kept():
    assert remove_vowels('aaBAA') == 'B'


def test_r1_no_vowels_returns_unchanged():
    assert remove_vowels('zbcd') == 'zbcd'


# R1 — caminho de cada vogal individualmente (comparação com lista de vogais minúsculas).

@pytest.mark.parametrize("vowel", ["a", "e", "i", "o", "u"])
def test_r1_each_lowercase_vowel_is_removed(vowel):
    assert remove_vowels(vowel) == ''


@pytest.mark.parametrize("vowel", ["A", "E", "I", "O", "U"])
def test_r1_each_uppercase_vowel_is_removed(vowel):
    assert remove_vowels(vowel) == ''


# R1 — valores-limite: caracteres próximos às vogais não devem ser removidos.

@pytest.mark.parametrize("char", ["b", "d", "f", "y", "z", "A" if False else "B", "Y", "Z"])
def test_r1_non_vowel_letters_near_boundaries_are_kept(char):
    assert remove_vowels(char) == char


def test_r1_vowel_like_non_ascii_is_kept():
    # 'á' não está na lista ["a", "e", "i", "o", "u"], portanto é mantido.
    assert remove_vowels('á') == 'á'


def test_r1_digits_and_punctuation_are_kept():
    assert remove_vowels('0123456789!?.,') == '0123456789!?.,'


def test_r1_whitespace_is_kept():
    assert remove_vowels(' \t\n') == ' \t\n'


def test_r1_vowels_interleaved_with_consonants():
    assert remove_vowels('hello world') == 'hll wrld'


def test_r1_all_vowels_in_sequence():
    assert remove_vowels('aeiouAEIOU') == ''


def test_r1_single_consonant_unchanged():
    assert remove_vowels('x') == 'x'


def test_r1_returns_string_type():
    result = remove_vowels('programacao')
    assert isinstance(result, str)
    assert result == 'prgrmcc'


# R1 — entradas inválidas: a implementação itera sobre o texto, então não-strings
# iteráveis geram resultado de tipo str ou levantam exceção conforme o caso.

def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        remove_vowels(None)


def test_r1_integer_input_raises_type_error():
    with pytest.raises(TypeError):
        remove_vowels(123)


def test_r1_list_of_characters_returns_string():
    # Lista de caracteres é iterável; s.lower() funciona para cada elemento str.
    assert remove_vowels(['a', 'b', 'c']) == 'bc'
