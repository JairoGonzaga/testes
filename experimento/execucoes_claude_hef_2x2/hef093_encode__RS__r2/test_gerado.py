import pytest
from alvo import encode


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_example_test():
    assert encode('test') == 'TGST'


def test_r1_docstring_example_this_is_a_message():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


# ---------------------------------------------------------------------------
# R1 - Troca de caixa (swapcase) em todas as letras
# ---------------------------------------------------------------------------

def test_r1_swaps_case_of_consonants_lowercase_to_upper():
    # 'b' -> 'B', 'c' -> 'C' (consoantes não são substituídas)
    assert encode('bc') == 'BC'


def test_r1_swaps_case_of_consonants_upper_to_lower():
    assert encode('BC') == 'bc'


def test_r1_swaps_case_mixed_consonants():
    assert encode('BcDf') == 'bCdF'


def test_r1_swaps_case_of_vowel_lowercase_then_replaces():
    # 'a' -> 'A' via swapcase, depois 'A' é vogal -> chr(ord('A')+2) = 'C'
    assert encode('a') == 'C'


def test_r1_swaps_case_of_vowel_uppercase_then_replaces():
    # 'A' -> 'a' via swapcase, depois 'a' é vogal -> 'c'
    assert encode('A') == 'c'


# ---------------------------------------------------------------------------
# R1 - Substituição de vogais (+2 posições no alfabeto, após swapcase)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("vowel, expected", [
    ('a', 'C'),  # 'a' -> swap 'A' -> 'C'
    ('e', 'G'),  # 'e' -> swap 'E' -> 'G'
    ('i', 'K'),  # 'i' -> swap 'I' -> 'K'
    ('o', 'Q'),  # 'o' -> swap 'O' -> 'Q'
    ('u', 'W'),  # 'u' -> swap 'U' -> 'W'
])
def test_r1_vowel_lowercase_replaced_after_swapcase(vowel, expected):
    assert encode(vowel) == expected


@pytest.mark.parametrize("vowel, expected", [
    ('A', 'c'),  # 'A' -> swap 'a' -> 'c'
    ('E', 'g'),  # 'E' -> swap 'e' -> 'g'
    ('I', 'k'),  # 'I' -> swap 'i' -> 'k'
    ('O', 'q'),  # 'O' -> swap 'o' -> 'q'
    ('U', 'w'),  # 'U' -> swap 'u' -> 'w'
])
def test_r1_vowel_uppercase_replaced_after_swapcase(vowel, expected):
    assert encode(vowel) == expected


def test_r1_consonant_is_not_replaced_only_case_swapped():
    assert encode('z') == 'Z'
    assert encode('Z') == 'z'


def test_r1_vowels_string_all_replaced():
    # 'aeiouAEIOU' -> swapcase -> 'AEIOUaeiou' -> 'CGKQWcgkqw'
    assert encode('aeiouAEIOU') == 'CGKQWcgkqw'


def test_r1_vowel_replacement_uses_vowel_after_swapcase_not_original():
    # Garante que a verificação de vogal ocorre após swapcase
    assert encode('E') == 'g'
    assert encode('e') == 'G'


# ---------------------------------------------------------------------------
# R1 - Caracteres não-vogais que não são letras (espaço, pontuação, dígitos)
# ---------------------------------------------------------------------------

def test_r1_space_is_preserved():
    assert encode(' ') == ' '


def test_r1_multiple_spaces_preserved():
    assert encode('a  b') == 'C  B'


def test_r1_digits_preserved_unchanged():
    assert encode('123') == '123'


def test_r1_punctuation_preserved_unchanged():
    assert encode('!?.,') == '!?.,'


def test_r1_mixed_digits_letters_punctuation():
    # 'a1!b' -> swap 'A1!B' -> 'C1!B'
    assert encode('a1!b') == 'C1!B'


# ---------------------------------------------------------------------------
# R1 - Caminhos de borda: entrada vazia e tamanho mínimo
# ---------------------------------------------------------------------------

def test_r1_empty_string_returns_empty_string():
    assert encode('') == ''


def test_r1_single_consonant_lowercase():
    assert encode('b') == 'B'


def test_r1_single_consonant_uppercase():
    assert encode('B') == 'b'


def test_r1_single_char_space_returns_space():
    assert encode(' ') == ' '


# ---------------------------------------------------------------------------
# R1 - Limites do alfabeto: vogais e vizinhos (comparações de fronteira)
# ---------------------------------------------------------------------------

def test_r1_vowel_boundary_just_before_a_is_consonant_b():
    # 'b' é o caractere imediatamente após 'a' e não é vogal
    assert encode('b') == 'B'


def test_r1_vowel_boundary_just_after_a_is_consonant_b_upper():
    assert encode('B') == 'b'


def test_r1_vowel_boundary_u_neighbors_are_consonants():
    # 't' antes de 'u' e 'v' depois, ambos consoantes
    assert encode('tv') == 'TV'
    assert encode('TV') == 'tv'


def test_r1_uppercase_vowel_boundary_neighbors():
    # 'D' e 'F' vizinhos de 'E'? aqui testamos vizinhos de vogais após swap
    assert encode('d') == 'D'
    assert encode('f') == 'F'


# ---------------------------------------------------------------------------
# R1 - Caminho de chr(ord(i)+2) para vogais: valores limítrofes resultantes
# ---------------------------------------------------------------------------

def test_r1_vowel_u_replaced_by_w_not_beyond_alphabet():
    # 'u' -> 'U' -> 'W' (sem extrapolar o alfabeto)
    assert encode('u') == 'W'
    assert encode('U') == 'w'


def test_r1_replacement_result_not_re_swapped():
    # Caracteres gerados pela substituição não são novamente trocados
    assert encode('a') == 'C'
    assert encode('C') == 'c'


# ---------------------------------------------------------------------------
# R1 - Entradas mistas e frases completas
# ---------------------------------------------------------------------------

def test_r1_sentence_with_only_consonants():
    assert encode('Hello') == 'hGLLQ'.replace('G', 'G')  # validação abaixo
    # 'Hello' -> swap 'hELLO' -> vogais E,O -> G,Q -> 'hGLLQ'


def test_r1_sentence_mixed_case_and_spaces():
    assert encode('Hello World') == 'hGLLQ wQRLD'


def test_r1_sentence_with_all_vowels_and_consonants():
    assert encode('abcde') == 'CBcGD'


def test_r1_long_message_regression():
    msg = 'This is a message'
    assert encode(msg) == 'tHKS KS C MGSSCGG'


def test_r1_repeated_vowels():
    assert encode('aaa') == 'CCC'
    assert encode('AAA') == 'ccc'


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: propagação de exceção)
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
    # bytes não possui swapcase com a mesma semântica de str -> AttributeError
    with pytest.raises(AttributeError):
        encode(b'test')
