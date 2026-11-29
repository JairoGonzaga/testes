import pytest

from alvo import is_palindrome


# R1 - exemplos da docstring


def test_r1_empty_string_is_palindrome():
    assert is_palindrome('') is True


def test_r1_odd_length_palindrome_aba():
    assert is_palindrome('aba') is True


def test_r1_all_same_chars_is_palindrome():
    assert is_palindrome('aaaaa') is True


def test_r1_non_palindrome_zbcd():
    assert is_palindrome('zbcd') is False


# R1 - caminhos do laço e do if (retorno False no primeiro mismatch)


def test_r1_single_char_is_palindrome():
    # laço executa uma vez; i=0 compara com o mesmo caractere
    assert is_palindrome('a') is True


def test_r1_even_length_palindrome():
    # número par de caracteres: o laço percorre a metade e confere todos os pares
    assert is_palindrome('abba') is True


def test_r1_even_length_non_palindrome_mismatch_at_first_pair():
    # primeiro par (i=0) já diverge -> return False antecipado
    assert is_palindrome('abca') is False


def test_r1_even_length_non_palindrome_mismatch_at_last_pair():
    # divergência apenas no último par da metade (i = metade-1)
    assert is_palindrome('abcb') is False


def test_r1_mismatch_in_second_half_only():
    # i=0 e i=1 batem, divergência no par seguinte
    assert is_palindrome('aabxaa') is False


def test_r1_two_chars_equal_is_palindrome():
    assert is_palindrome('aa') is True


def test_r1_two_chars_different_is_not_palindrome():
    # menor entrada com mismatch possível
    assert is_palindrome('ab') is False


def test_r1_odd_length_middle_char_is_irrelevant():
    # caractere central (i == len-1-i) é sempre comparado com ele mesmo
    assert is_palindrome('abcba') is True


def test_r1_odd_length_mismatch_next_to_middle():
    # diverge logo ao lado do centro
    assert is_palindrome('abcab') is False


# R1 - sensibilidade a caso e a caracteres não alfanuméricos (comparação literal)


def test_r1_case_sensitive_mismatch():
    # 'A' != 'a' -> o código não normaliza maiúsculas
    assert is_palindrome('Aa') is False


def test_r1_case_sensitive_palindrome_with_same_case():
    assert is_palindrome('AbA') is True


def test_r1_spaces_are_significant():
    # espaço é caractere comum para o código
    assert is_palindrome('a a') is True
    assert is_palindrome('ab a') is False


def test_r1_punctuation_is_significant():
    assert is_palindrome('a,a') is True
    assert is_palindrome('a,b') is False


def test_r1_unicode_characters_compared_literally():
    assert is_palindrome('ááá') is True
    assert is_palindrome('áéá') is True
    assert is_palindrome('áé') is False


# R1 - entradas inválidas (o código não as trata explicitamente)


def test_r1_none_input_raises_type_error():
    # len(None) levanta TypeError
    with pytest.raises(TypeError):
        is_palindrome(None)


def test_r1_integer_input_raises_type_error():
    # len(int) levanta TypeError
    with pytest.raises(TypeError):
        is_palindrome(12321)


def test_r1_list_input_is_accepted_by_duck_typing():
    # listas também suportam indexação e len; o código não restringe o tipo
    assert is_palindrome([1, 2, 1]) is True
    assert is_palindrome([1, 2, 3]) is False


def test_r1_tuple_input_is_accepted_by_duck_typing():
    assert is_palindrome((1, 2, 1)) is True
    assert is_palindrome((1, 2, 3)) is False
