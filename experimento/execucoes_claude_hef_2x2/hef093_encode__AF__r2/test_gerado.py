import pytest
from alvo import encode


# R1 — Troca de caixa de todas as letras.
def test_r1_swaps_case_of_all_letters_lowercase_input():
    # 'test' -> consoantes t, s trocam caixa; vogais e -> G (e+2 = g), como vogal troca também caixa
    assert encode('test') == 'TGST'


def test_r1_swaps_case_of_all_letters_uppercase_input():
    # Entrada em maiúsculas: consoantes viram minúsculas
    assert encode('TEST') == 'tgst'


def test_r1_swaps_case_of_consonants_only():
    # Sem vogais: apenas a troca de caixa é aplicada
    assert encode('bcd') == 'BCD'
    assert encode('BCD') == 'bcd'


# R1 — Substituição de vogais pela letra 2 posições à frente no alfabeto.
def test_r1_replaces_vowels_with_letter_two_ahead_lowercase():
    # a->c, e->g, i->k, o->q, u->w (com troca de caixa resultante em maiúscula)
    assert encode('a') == 'C'
    assert encode('e') == 'G'
    assert encode('i') == 'K'
    assert encode('o') == 'Q'
    assert encode('u') == 'W'


def test_r1_replaces_vowels_with_letter_two_ahead_uppercase():
    # Vogais maiúsculas também são substituídas e a caixa é trocada
    assert encode('A') == 'c'
    assert encode('E') == 'g'
    assert encode('I') == 'k'
    assert encode('O') == 'q'
    assert encode('U') == 'w'


# R1 — Valores-limite do deslocamento: vogais próximas ao fim do alfabeto.
def test_r1_vowel_u_shift_crosses_no_wraparound_to_w():
    # 'u' é a última vogal; seu deslocamento de +2 cai em 'w' (sem passar do 'z')
    assert encode('u') == 'W'
    assert encode('U') == 'w'


# R1 — Exemplo da docstring com espaços e múltiplas palavras.
def test_r1_docstring_example_with_spaces():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


# R1 — Entrada vazia.
def test_r1_empty_string_returns_empty_string():
    assert encode('') == ''


# R1 — "Assume only letters": testes com apenas letras, sem vogais e sem consoantes.
def test_r1_only_vowels_are_all_replaced():
    assert encode('aeiou') == 'CGKQW'
    assert encode('AEIOU') == 'cgkqw'


def test_r1_mixed_case_vowels_and_consonants():
    assert encode('aBcDe') == 'CbCdG'
