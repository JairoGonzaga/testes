import pytest
from alvo import encode


# R1: troca maiúsculas/minúsculas de todas as letras
def test_r1_swaps_case_of_lowercase_consonants():
    # 't' -> 'T' (troca de caso); 's' -> 'S'
    assert encode('ts') == 'TS'


def test_r1_swaps_case_of_uppercase_consonants():
    assert encode('TS') == 'ts'


def test_r1_swaps_case_mixed_consonants():
    assert encode('Tt') == 'tT'


# R1: vogais são substituídas pela letra 2 posições à frente no alfabeto (e o caso também é trocado)
def test_r1_replaces_lowercase_vowel_with_letter_two_ahead_and_swaps_case():
    # 'a' -> 'c' -> swap -> 'C'
    assert encode('a') == 'C'


def test_r1_replaces_uppercase_vowel_with_letter_two_ahead_and_swaps_case():
    # 'A' -> 'C' -> swap -> 'c'
    assert encode('A') == 'c'


def test_r1_vowel_e_maps_to_g():
    # 'e' -> 'g' -> 'G'
    assert encode('e') == 'G'


def test_r1_vowel_i_maps_to_k():
    # 'i' -> 'k' -> 'K'
    assert encode('i') == 'K'


def test_r1_vowel_o_maps_to_q():
    # 'o' -> 'q' -> 'Q'
    assert encode('o') == 'Q'


def test_r1_vowel_u_maps_to_w():
    # 'u' -> 'w' -> 'W'
    assert encode('u') == 'W'


# R1: exemplo da docstring
def test_r1_docstring_example_test():
    assert encode('test') == 'TGST'


# R1: exemplo da docstring com espaços e maiúsculas
def test_r1_docstring_example_this_is_a_message():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


# R1: espaços e separadores permanecem inalterados (não são letras)
def test_r1_spaces_are_preserved():
    assert encode('a b') == 'C B'


def test_r1_only_spaces_unchanged():
    assert encode('   ') == '   '


# R1: vogais próximas ao fim do alfabeto (fronteira: 'y' e 'z' não são vogais, não devem ser alteradas por essa regra)
def test_r1_non_vowel_y_only_swaps_case():
    assert encode('y') == 'Y'


def test_r1_non_vowel_z_only_swaps_case():
    assert encode('Z') == 'z'


# R1: cadeia vazia (fronteira)
def test_r1_empty_string_returns_empty_string():
    assert encode('') == ''


# R1: mensagem apenas com vogais
def test_r1_all_vowels_message():
    # 'aeiou' -> 'CGKQW' com caso trocado -> 'cgkqw' original minúsculo vira maiúsculo
    assert encode('aeiou') == 'CGKQW'


# R1: mensagem apenas com consoantes (apenas troca de caso)
def test_r1_all_consonants_message_only_swaps_case():
    assert encode('bcd') == 'BCD'
