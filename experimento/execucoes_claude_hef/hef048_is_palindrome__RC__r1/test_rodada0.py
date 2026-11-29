import pytest

from alvo import is_palindrome


# R1 — Verifica se a string fornecida é um palíndromo (exemplos da docstring)

def test_r1_empty_string_is_palindrome():
    # Caminho: laço não executa (len == 0), retorna True
    assert is_palindrome('') is True


def test_r1_single_char_is_palindrome():
    # Limite: len == 1, laço executa uma vez comparando o caractere consigo mesmo
    assert is_palindrome('a') is True


def test_r1_two_equal_chars_is_palindrome():
    # Limite: menor tamanho par, texto espelhado
    assert is_palindrome('aa') is True


def test_r1_two_different_chars_is_not_palindrome():
    # Limite: menor tamanho par, texto não espelhado
    assert is_palindrome('ab') is False


def test_r1_odd_length_palindrome_docstring_example():
    assert is_palindrome('aba') is True


def test_r1_all_same_chars_docstring_example():
    assert is_palindrome('aaaaa') is True


def test_r1_non_palindrome_docstring_example():
    assert is_palindrome('zbcd') is False


# R1 — Caminhos do laço e do retorno

def test_r1_mismatch_at_first_position_returns_false():
    # Caminho: primeira comparação falha (i == 0), retorno antecipado False
    assert is_palindrome('abca') is False


def test_r1_mismatch_in_middle_returns_false():
    # Caminho: falha ocorre após algumas comparações bem-sucedidas
    assert is_palindrome('abcxba') is False


def test_r1_mismatch_only_on_second_half_returns_false():
    # Caminho: as primeiras metades coincidem em caracteres mas a comparação
    # do lado espelhado falha mais adiante no laço
    assert is_palindrome('abcdeabxd') is False


def test_r1_even_length_palindrome_returns_true():
    # Caminho: laço percorre toda a string sem divergência (tamanho par)
    assert is_palindrome('abccba') is True


def test_r1_odd_length_palindrome_with_center_returns_true():
    # Caminho: laço percorre toda a string sem divergência (tamanho ímpar,
    # caractere central comparado consigo mesmo)
    assert is_palindrome('abcba') is True


def test_r1_mismatch_only_at_last_pair_returns_false():
    # Caminho: divergência apenas no último par comparado (i == len//2 - 1)
    assert is_palindrome('abcdeb') is False


# R1 — Sensibilidade a maiúsculas/minúsculas e caracteres especiais
# (o código compara caracteres literalmente, sem normalização)

def test_r1_case_sensitive_mismatch_returns_false():
    # 'A' != 'a': a função não normaliza caixa
    assert is_palindrome('Aa') is False


def test_r1_case_sensitive_palindrome_with_uppercase_returns_true():
    assert is_palindrome('AbBA') is False


def test_r1_spaces_are_compared_literally():
    # Espaço não é removido: 'a a' é palíndromo, 'a  a' também
    assert is_palindrome('a a') is True
    assert is_palindrome('ab a') is False


def test_r1_punctuation_is_compared_literally():
    assert is_palindrome('a,a') is True
    assert is_palindrome('a,b') is False


def test_r1_unicode_palindrome_returns_true():
    assert is_palindrome('ótó') is True


def test_r1_unicode_non_palindrome_returns_false():
    assert is_palindrome('ação') is False


# R1 — Entradas inválidas (o código não as trata explicitamente)

def test_r1_none_input_raises_type_error():
    # len(None) levanta TypeError
    with pytest.raises(TypeError):
        is_palindrome(None)


def test_r1_integer_input_raises_type_error():
    # len(123) levanta TypeError
    with pytest.raises(TypeError):
        is_palindrome(123)


def test_r1_list_input_is_handled_like_sequence():
    # Lista é sequência indexável: funciona com elementos comparáveis
    assert is_palindrome([1, 2, 1]) is True
    assert is_palindrome([1, 2, 3]) is False


def test_r1_tuple_input_is_handled_like_sequence():
    assert is_palindrome((1, 1)) is True
    assert is_palindrome((1, 2)) is False
