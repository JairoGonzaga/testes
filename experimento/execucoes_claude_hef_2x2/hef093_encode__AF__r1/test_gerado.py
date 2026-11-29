import pytest
from alvo import encode


# R1 — Troca maiúsculas/minúsculas de todas as letras.
def test_r1_swaps_case_of_all_letters_in_mixed_word():
    # 'Test' -> 'tEST' antes da substituição de vogais; verificamos a troca de caso
    # isoladamente com uma consoante-only word.
    assert encode('TSTNG') == 'tstng'


def test_r1_lowercase_consonants_become_uppercase():
    assert encode('bcd') == 'BCD'


def test_r1_uppercase_consonants_become_lowercase():
    assert encode('BCD') == 'bcd'


# R1 — Vogais são substituídas pela letra 2 posições à frente no alfabeto inglês.
def test_r1_vowel_a_replaced_by_c_with_case_swapped():
    # 'a' -> 'c' (2 à frente) e, após a troca de caso, vira 'C'.
    assert encode('a') == 'C'


def test_r1_vowel_e_replaced_by_g_with_case_swapped():
    assert encode('e') == 'G'


def test_r1_vowel_i_replaced_by_k_with_case_swapped():
    assert encode('i') == 'K'


def test_r1_vowel_o_replaced_by_q_with_case_swapped():
    assert encode('o') == 'Q'


def test_r1_vowel_u_replaced_by_w_with_case_swapped():
    assert encode('u') == 'W'


def test_r1_uppercase_vowels_are_replaced_and_case_swapped():
    # 'A' -> 'C' (2 à frente) e, após a troca de caso, vira 'c'.
    assert encode('A') == 'c'
    assert encode('E') == 'g'
    assert encode('I') == 'k'
    assert encode('O') == 'q'
    assert encode('U') == 'w'


# R1 — Exemplo da docstring.
def test_r1_docstring_example_test():
    assert encode('test') == 'TGST'


def test_r1_docstring_example_this_is_a_message():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


# R1 — Fronteiras do alfabeto: vogais próximas ao fim não são vogais "2 à frente" válidas
# no sentido de wrap-around; a regra só define deslocamento de 2 posições, então testamos
# apenas o caso de vogais em posições limítrofes do alfabeto (u -> w, o -> q).
def test_r1_boundary_vowel_u_shifts_to_w_not_wrapping():
    assert encode('u') == 'W'
    assert encode('U') == 'w'


# R1 — Mensagem vazia.
def test_r1_empty_string_returns_empty_string():
    assert encode('') == ''


# R1 — Apenas letras: entrada com somente letras de ambos os casos.
def test_r1_only_letters_all_vowels_mixed_case():
    assert encode('aEiOu') == 'CgKqW'


# R1 — Preservação de consoantes apenas com troca de caso.
def test_r1_consonants_only_have_case_swapped():
    assert encode('bcdfg') == 'BCDFG'
    assert encode('BCDFG') == 'bcdfg'
