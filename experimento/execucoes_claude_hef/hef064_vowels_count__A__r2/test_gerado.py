import pytest
from alvo import vowels_count


# R1 — Contagem de vogais (a, e, i, o, u) e 'y' apenas no final da palavra.

def test_r1_docstring_example_abcde():
    # Exemplo da docstring: 'a' e 'e' são vogais.
    assert vowels_count("abcde") == 2


def test_r1_docstring_example_acedy_uppercase():
    # Exemplo da docstring: letras maiúsculas, 'y' final conta como vogal.
    assert vowels_count("ACEDY") == 3


def test_r1_empty_string_returns_zero():
    # Fronteira: string vazia não possui vogais.
    assert vowels_count("") == 0


def test_r1_no_vowels_returns_zero():
    # Consoantes apenas.
    assert vowels_count("bcdfg") == 0


def test_r1_all_five_vowels():
    # Cada uma das cinco vogais é contada.
    assert vowels_count("aeiou") == 5


def test_r1_all_vowels_uppercase():
    # Letras maiúsculas são tratadas como vogais.
    assert vowels_count("AEIOU") == 5


def test_r1_mixed_case_vowels():
    assert vowels_count("AeIoU") == 5


def test_r1_repeated_vowels_are_all_counted():
    assert vowels_count("banana") == 3


def test_r1_y_at_end_is_counted_lowercase():
    # 'y' apenas quando está no final da palavra.
    assert vowels_count("y") == 1
    assert vowels_count("sky") == 1


def test_r1_y_at_end_is_counted_uppercase():
    assert vowels_count("Y") == 1
    assert vowels_count("SKY") == 1


def test_r1_y_not_at_end_is_not_counted():
    # 'y' no meio ou início não é vogal.
    assert vowels_count("yes") == 1  # apenas 'e'; 'y' inicial não conta
    assert vowels_count("myth") == 0  # 'y' no meio não conta
    assert vowels_count("yyy") == 1  # apenas o 'y' final conta


def test_r1_y_only_at_end_with_other_vowels():
    # 'a' e 'y' final.
    assert vowels_count("ayy") == 2  # 'a' + 'y' final
    assert vowels_count("aey") == 3  # 'a', 'e', 'y' final


def test_r1_word_with_y_middle_and_end():
    # 'y' no meio não conta, 'y' final conta.
    assert vowels_count("yesterday") == 3  # 'e', 'a', 'y' final


def test_r1_single_consonant_returns_zero():
    # Fronteira: uma única consoante.
    assert vowels_count("b") == 0


def test_r1_single_vowel_returns_one():
    # Fronteira: uma única vogal.
    assert vowels_count("a") == 1
    assert vowels_count("E") == 1
