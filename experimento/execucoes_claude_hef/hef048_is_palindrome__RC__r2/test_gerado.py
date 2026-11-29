import pytest

from alvo import is_palindrome


# R1 — Comportamento descrito na docstring (exemplos canônicos)

def test_r1_empty_string_is_palindrome():
    assert is_palindrome('') is True


def test_r1_odd_length_palindrome():
    assert is_palindrome('aba') is True


def test_r1_all_same_characters_is_palindrome():
    assert is_palindrome('aaaaa') is True


def test_r1_non_palindrome_returns_false():
    assert is_palindrome('zbcd') is False


# R1 — Caminhos do laço e do if (condição de retorno False)

def test_r1_single_character_is_palindrome():
    # Laço executa uma iteração; text[0] == text[0]
    assert is_palindrome('a') is True


def test_r1_even_length_palindrome():
    # Comprimento par: nenhum caractere central isolado
    assert is_palindrome('abba') is True


def test_r1_even_length_non_palindrome():
    assert is_palindrome('abca') is False


def test_r1_mismatch_at_first_comparison_returns_false():
    # i = 0 falha imediatamente
    assert is_palindrome('ab') is False


def test_r1_mismatch_in_middle_returns_false():
    # Diferença próxima ao centro, após comparações iguais nas bordas
    assert is_palindrome('aabxaa') is False


def test_r1_two_equal_characters_is_palindrome():
    assert is_palindrome('aa') is True


def test_r1_two_different_characters_is_not_palindrome():
    assert is_palindrome('ab') is False


# R1 — Sensibilidade a maiúsculas/minúsculas (comparação exata de caracteres)

def test_r1_case_sensitive_mismatch_returns_false():
    assert is_palindrome('Aa') is False


def test_r1_case_sensitive_palindrome_with_same_case():
    assert is_palindrome('AaA') is True


# R1 — Caracteres não alfanuméricos e espaços são comparados literalmente

def test_r1_spaces_are_not_ignored():
    # 'a a' é palíndromo; 'a  a' também; mas 'a b' não
    assert is_palindrome('a a') is True
    assert is_palindrome('a b') is False


def test_r1_punctuation_is_not_ignored():
    assert is_palindrome('ab,ba') is True
    assert is_palindrome('a,b') is False


def test_r1_unicode_characters_compared_literally():
    assert is_palindrome('ááá') is True
    assert is_palindrome('áéá') is True
    assert is_palindrome('áé') is False


# R1 — Entradas inválidas (comportamento atual: não são tratadas explicitamente)

def test_r1_none_input_raises_type_error():
    # len(None) levanta TypeError
    with pytest.raises(TypeError):
        is_palindrome(None)


def test_r1_non_sequence_input_raises_type_error():
    # int não possui len()
    with pytest.raises(TypeError):
        is_palindrome(12321)


def test_r1_list_input_works_because_indexing_is_generic():
    # O código é genérico sobre sequências indexáveis com len()
    assert is_palindrome([1, 2, 1]) is True
    assert is_palindrome([1, 2, 3]) is False


def test_r1_tuple_input_works_because_indexing_is_generic():
    assert is_palindrome((1, 2, 1)) is True
    assert is_palindrome((1, 2, 3)) is False
