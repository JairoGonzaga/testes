import pytest

from alvo import is_palindrome


# R1 — Verifica se a string fornecida é um palíndromo (exemplos da docstring)

def test_r1_empty_string_is_palindrome():
    assert is_palindrome('') is True


def test_r1_odd_length_palindrome_aba():
    assert is_palindrome('aba') is True


def test_r1_all_same_characters_is_palindrome():
    assert is_palindrome('aaaaa') is True


def test_r1_non_palindrome_zbcd():
    assert is_palindrome('zbcd') is False


# R1 — Caminho do laço: string de um único caractere (laço executa uma vez, i == len-1-i)

def test_r1_single_character_is_palindrome():
    assert is_palindrome('a') is True


# R1 — Comprimento par (laço percorre a string inteira sem cruzamento de índice central)

def test_r1_even_length_palindrome():
    assert is_palindrome('abba') is True


def test_r1_even_length_non_palindrome():
    assert is_palindrome('abca') is False


# R1 — Ramo `if text[i] != text[len(text)-1-i]` verdadeiro na primeira comparação (extremidades)

def test_r1_first_and_last_differ_returns_false():
    assert is_palindrome('ab') is False


def test_r1_first_and_last_differ_long_string():
    assert is_palindrome('abcdefg') is False


# R1 — Diferença apenas no meio (laço precisa avançar até o meio antes de detectar)



def test_r1_mismatch_near_center_even_length():
    assert is_palindrome('abccxa') is False


# R1 — Diferença no segundo caractere (a primeira comparação passa, a segunda falha)

def test_r1_mismatch_second_pair():
    assert is_palindrome('aabc') is False


# R1 — Sensibilidade a maiúsculas/minúsculas (comparação exata de caracteres)

def test_r1_case_sensitive_mismatch():
    assert is_palindrome('Aa') is False


def test_r1_case_sensitive_palindrome_with_same_case():
    assert is_palindrome('AaA') is True


# R1 — Caracteres não alfanuméricos são tratados como caracteres comuns (sem normalização)



def test_r1_punctuation_is_not_ignored():
    assert is_palindrome('ab,ba') is True
    assert is_palindrome('a,b') is False


# R1 — Caracteres Unicode são comparados como caracteres individuais

def test_r1_unicode_palindrome():
    assert is_palindrome('ação') is False
    assert is_palindrome('ãoã') is True


# R1 — Strings com dígitos

def test_r1_numeric_string_palindrome():
    assert is_palindrome('12321') is True


def test_r1_numeric_string_non_palindrome():
    assert is_palindrome('12345') is False


# R1 — Entradas inválidas: o código não valida tipo; a função depende de len() e indexação

def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        is_palindrome(None)


def test_r1_integer_input_raises_type_error():
    with pytest.raises(TypeError):
        is_palindrome(12321)


def test_r1_list_input_is_accepted_by_sequence_logic():
    assert is_palindrome([1, 2, 1]) is True
    assert is_palindrome([1, 2, 3]) is False


# R1 — Retorno sempre booleano explícito (True/False, não valores truthy)

def test_r1_return_type_is_bool_true():
    assert type(is_palindrome('aba')) is bool


def test_r1_return_type_is_bool_false():
    assert type(is_palindrome('abc')) is bool
