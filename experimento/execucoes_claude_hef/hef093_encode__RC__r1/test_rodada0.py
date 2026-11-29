import pytest
from alvo import encode


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_docstring_example_test():
    assert encode('test') == 'TGST'


def test_r1_docstring_example_this_is_a_message():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


# ---------------------------------------------------------------------------
# R1 — Inversão de caixa (swapcase) em letras que não são vogais
# ---------------------------------------------------------------------------

def test_r1_swaps_case_of_consonants_lower_to_upper():
    assert encode('bcd') == 'BCD'


def test_r1_swaps_case_of_consonants_upper_to_lower():
    assert encode('BCD') == 'bcd'


def test_r1_swaps_case_mixed_consonants():
    assert encode('BcD') == 'bCd'


# ---------------------------------------------------------------------------
# R1 — Substituição de vogais: cada vogal minúscula é deslocada +2
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("vowel, expected", [
    ('a', 'C'),  # 'a' -> swapcase 'A' -> 'C'
    ('e', 'G'),  # 'e' -> 'E' -> 'G'
    ('i', 'K'),  # 'i' -> 'I' -> 'K'
    ('o', 'Q'),  # 'o' -> 'O' -> 'Q'
    ('u', 'W'),  # 'u' -> 'U' -> 'W'
])
def test_r1_lowercase_vowels_replaced_after_swapcase(vowel, expected):
    assert encode(vowel) == expected


@pytest.mark.parametrize("vowel, expected", [
    ('A', 'c'),  # 'A' -> swapcase 'a' -> 'c'
    ('E', 'g'),  # 'E' -> 'e' -> 'g'
    ('I', 'k'),  # 'I' -> 'i' -> 'k'
    ('O', 'q'),  # 'O' -> 'o' -> 'q'
    ('U', 'w'),  # 'U' -> 'u' -> 'w'
])
def test_r1_uppercase_vowels_replaced_after_swapcase(vowel, expected):
    assert encode(vowel) == expected


def test_r1_vowel_replacement_happens_after_swapcase():
    # 'a' vira 'A' pelo swapcase, e só então 'A' está em `vowels` -> 'C'.
    # Sem o swapcase prévio, 'a' seria 'c' (não 'C').
    assert encode('a') == 'C'
    assert encode('A') == 'c'


# ---------------------------------------------------------------------------
# R1 — Não-vogais preservadas (apenas inversão de caixa)
# ---------------------------------------------------------------------------

def test_r1_all_consonants_only_swap_case():
    assert encode('bcdfghjklmnpqrstvwxyz') == 'BCDFGHJKLMNPQRSTVWXYZ'


def test_r1_all_consonants_uppercase_only_swap_case():
    assert encode('BCDFGHJKLMNPQRSTVWXYZ') == 'bcdfghjklmnpqrstvwxyz'


# ---------------------------------------------------------------------------
# R1 — Vogais em contexto de palavra
# ---------------------------------------------------------------------------

def test_r1_all_lowercase_vowels_in_sequence():
    assert encode('aeiou') == 'CGKQW'


def test_r1_all_uppercase_vowels_in_sequence():
    assert encode('AEIOU') == 'cgkqw'


def test_r1_mixed_vowels_in_sequence():
    assert encode('aEiOu') == 'CgKqW'


def test_r1_vowel_only_word_test_ae():
    assert encode('ae') == 'CG'


# ---------------------------------------------------------------------------
# R1 — Espaços e caracteres não alfabéticos preservados
# (a especificação diz "Assume only letters", mas o código atual os preserva)
# ---------------------------------------------------------------------------

def test_r1_space_preserved():
    assert encode('a b') == 'C B'


def test_r1_multiple_spaces_preserved():
    assert encode('a  b') == 'C  B'


def test_r1_leading_and_trailing_spaces_preserved():
    assert encode(' a ') == ' C '


def test_r1_digits_preserved_unchanged():
    assert encode('a1b2') == 'C1B2'


def test_r1_punctuation_preserved_unchanged():
    assert encode('a,b.!') == 'C,B.!'


# ---------------------------------------------------------------------------
# R1 — Limites: entrada vazia e caracteres de fronteira do alfabeto
# ---------------------------------------------------------------------------

def test_r1_empty_string_returns_empty_string():
    assert encode('') == ''


def test_r1_single_non_vowel_lowercase_boundary_b():
    assert encode('b') == 'B'


def test_r1_single_non_vowel_uppercase_boundary_B():
    assert encode('B') == 'b'


def test_r1_letter_before_vowel_range_d_not_vowel():
    # 'd' é o caractere logo após 'c' e não é vogal: apenas troca de caixa
    assert encode('d') == 'D'


def test_r1_letter_after_vowel_range_v_not_vowel():
    # 'v' é o caractere logo após 'u' e não é vogal
    assert encode('v') == 'V'


def test_r1_letter_y_not_treated_as_vowel():
    assert encode('y') == 'Y'
    assert encode('Y') == 'y'


def test_r1_letter_z_last_letter_boundary():
    assert encode('z') == 'Z'
    assert encode('Z') == 'z'


def test_r1_letter_a_first_letter_boundary_vowel():
    # 'a' é o primeiro caractere do alfabeto e é vogal
    assert encode('a') == 'C'


def test_r1_letter_u_last_vowel_boundary():
    # 'u' é a última vogal da lista e mapeia para 'w'
    assert encode('u') == 'W'


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / tipos não suportados
# ---------------------------------------------------------------------------

def test_r1_none_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        encode(None)


def test_r1_integer_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        encode(123)


def test_r1_list_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        encode(['a', 'b'])


def test_r1_bytes_input_raises_attribute_error():
    # bytes não possui swapcase() com retorno de str compatível no fluxo atual
    with pytest.raises((AttributeError, TypeError)):
        encode(b'abc')


# ---------------------------------------------------------------------------
# R1 — Unicode fora do ASCII: letras não-ASCII não são vogais do mapa
# ---------------------------------------------------------------------------

def test_r1_non_ascii_letter_swapcase_only():
    # 'é' não está em "aeiouAEIOU", então não é substituída, apenas tem a caixa invertida
    assert encode('é') == 'É'


def test_r1_non_ascii_uppercase_swapcase_only():
    assert encode('É') == 'é'
