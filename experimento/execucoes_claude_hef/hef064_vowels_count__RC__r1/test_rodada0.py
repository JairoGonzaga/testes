import pytest
from alvo import vowels_count


# R1 - Contagem de vogais 'aeiouAEIOU' e 'y'/'Y' somente no final da palavra

# --- Exemplos da docstring ---

def test_r1_docstring_example_abcde():
    assert vowels_count("abcde") == 2


def test_r1_docstring_example_ACEDY():
    assert vowels_count("ACEDY") == 3


# --- Vogais minúsculas e maiúsculas ---

@pytest.mark.parametrize("word,expected", [
    ("a", 1),
    ("e", 1),
    ("i", 1),
    ("o", 1),
    ("u", 1),
    ("A", 1),
    ("E", 1),
    ("I", 1),
    ("O", 1),
    ("U", 1),
])
def test_r1_single_vowel_each(word, expected):
    assert vowels_count(word) == expected


def test_r1_all_lowercase_vowels():
    assert vowels_count("aeiou") == 5


def test_r1_all_uppercase_vowels():
    assert vowels_count("AEIOU") == 5


def test_r1_mixed_case_vowels():
    assert vowels_count("aEiOu") == 5




# --- Consoantes não contam ---

@pytest.mark.parametrize("word", ["b", "c", "d", "z", "B", "Z", "bcdfg", "BCDFG"])
def test_r1_consonants_only_return_zero(word):
    assert vowels_count(word) == 0


def test_r1_consonants_only_word_with_y_not_at_end_returns_zero():
    assert vowels_count("ybcdf") == 0


# --- 'y'/'Y' somente no final ---

def test_r1_y_at_end_lowercase_counts():
    assert vowels_count("y") == 1


def test_r1_y_at_end_uppercase_counts():
    assert vowels_count("Y") == 1


def test_r1_y_at_end_of_word_counts_as_vowel():
    assert vowels_count("pony") == 2  # o + y final


def test_r1_uppercase_Y_at_end_counts_as_vowel():
    assert vowels_count("PONY") == 2


def test_r1_y_not_at_end_does_not_count():
    assert vowels_count("yes") == 1  # apenas 'e'


def test_r1_y_in_middle_does_not_count():
    assert vowels_count("syllable") == 2  # 'a' e 'e'; 'y' no meio não conta


def test_r1_y_at_start_does_not_count():
    assert vowels_count("yoga") == 2  # 'o' e 'a'


def test_r1_y_at_end_with_other_y_in_middle():
    assert vowels_count("yyy") == 1  # apenas o último 'y'


def test_r1_multiple_y_all_non_final_do_not_count():
    assert vowels_count("ygyhy") == 1  # somente o y final


def test_r1_vowel_then_y_at_end():
    assert vowels_count("ay") == 2


def test_r1_y_only_vowel_at_end_with_no_other_vowels():
    assert vowels_count("hmmy") == 1


def test_r1_y_at_end_after_consonants_only():
    assert vowels_count("bcdy") == 1


def test_r1_vowel_at_end_not_double_counted():
    assert vowels_count("abcde") == 2  # 'e' final conta uma vez


def test_r1_uppercase_Y_not_at_end_does_not_count():
    assert vowels_count("YES") == 1  # apenas 'E'


# --- Ramo do if: último caractere não é 'y'/'Y' ---

def test_r1_last_char_not_y_no_bonus():
    assert vowels_count("ab") == 1


def test_r1_last_char_is_consonant_other_than_y():
    assert vowels_count("aeiouz") == 5


# --- Valores-limite de tamanho ---

def test_r1_single_char_vowel_boundary():
    assert vowels_count("a") == 1


def test_r1_single_char_consonant_boundary():
    assert vowels_count("b") == 0


def test_r1_single_char_y_boundary():
    assert vowels_count("y") == 1


def test_r1_two_chars_minimum_for_middle_logic():
    assert vowels_count("yy") == 1


# --- Entradas inválidas ---

def test_r1_empty_string_raises_index_error():
    # s[-1] é acessado sem verificação de tamanho
    with pytest.raises(IndexError):
        vowels_count("")


def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        vowels_count(None)


def test_r1_integer_input_raises_type_error():
    with pytest.raises(TypeError):
        vowels_count(123)


# --- Caracteres não alfabéticos ---

def test_r1_spaces_are_not_vowels():
    assert vowels_count("a e i") == 3


def test_r1_digits_are_not_vowels():
    assert vowels_count("a1e2i3") == 3


def test_r1_punctuation_is_not_vowel():
    assert vowels_count("a,e.i!") == 3


def test_r1_accented_vowels_are_not_counted():
    # Apenas 'aeiouAEIOU' são vogais segundo o código
    assert vowels_count("áéíóú") == 0


def test_r1_non_ascii_letters_not_counted():
    assert vowels_count("ção") == 1  # apenas 'o'


def test_r1_whitespace_at_end_prevents_y_bonus():
    assert vowels_count("pony ") == 1  # último char é espaço, 'y' não é final


def test_r1_y_followed_by_space_does_not_count_bonus():
    assert vowels_count("y ") == 0


def test_r1_trailing_newline_prevents_y_bonus():
    assert vowels_count("pony\n") == 1


# --- Palavras reais ---

def test_r1_real_word_hello():
    assert vowels_count("hello") == 2


def test_r1_real_word_python():
    assert vowels_count("python") == 1  # 'o'; 'y' não é final


def test_r1_real_word_happy():
    assert vowels_count("happy") == 2  # 'a' + 'y' final


def test_r1_real_word_rhythm():
    assert vowels_count("rhythm") == 0  # 'y' no meio, não final


