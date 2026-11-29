"""Testes gerados pela condição B2 (agente v2) para hef014_all_prefixes."""

import math

import pytest

from alvo import all_prefixes


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: prefixos de 'abc' do menor para o maior
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_c2_r1():
    # [R1/normal] Palavra de duas letras gera dois prefixos em ordem crescente
    assert all_prefixes('ab') == ['a', 'ab']


def test_c3_r1():
    # [R1/normal] Palavra de quatro letras gera quatro prefixos
    assert all_prefixes('hello') == ['h', 'he', 'hel', 'hell', 'hello']


def test_c4_r1():
    # [R1/normal] String com um único caractere gera apenas ele mesmo
    assert all_prefixes('x') == ['x']


def test_c5_r1():
    # [R1/fronteira] String vazia não tem prefixos não vazios; retorna lista vazia
    assert all_prefixes('') == []


def test_c6_r1():
    # [R1/normal] Prefixos de string com espaços preservam o espaço
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_c7_r1():
    # [R1/normal] Caracteres repetidos geram prefixos distintos pelo comprimento
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_c8_r1():
    # [R1/normal] Diferenciação de maiúsculas e minúsculas nos prefixos
    assert all_prefixes('AbC') == ['A', 'Ab', 'AbC']


def test_c9_r1():
    # [R1/normal] Caracteres não alfabéticos (dígitos e símbolos) são tratados como os demais
    assert all_prefixes('1!a') == ['1', '1!', '1!a']


def test_c10_r1():
    # [R1/normal] Caracteres acentuados (Unicode) são tratados como caracteres comuns
    assert all_prefixes('são') == ['s', 'sã', 'são']


def test_c11_r1():
    # [R1/normal] Prefixos ordenados do menor para o maior: cada item é o anterior acrescido de um caractere
    assert all_prefixes('xyz') == ['x', 'xy', 'xyz']


def test_c12_r1():
    # [R1/normal] Primeiro elemento é sempre o primeiro caractere da entrada
    assert all_prefixes('python') == ['p', 'py', 'pyt', 'pyth', 'pytho', 'python']


def test_c13_r1():
    # [R1/normal] Último elemento é a própria string completa
    assert all_prefixes('testes') == ['t', 'te', 'tes', 'test', 'teste', 'testes']


def test_c14_r1():
    # [R1/normal] Quantidade de prefixos igual ao comprimento da string (dois caracteres)
    assert all_prefixes('zz') == ['z', 'zz']


def test_c15_r1():
    # [R1/normal] Quantidade de prefixos igual ao comprimento da string (cinco caracteres)
    assert all_prefixes('abcde') == ['a', 'ab', 'abc', 'abcd', 'abcde']


def test_c16_r1():
    # [R1/normal] Entrada com apenas espaços gera prefixos de espaços
    assert all_prefixes('  ') == [' ', '  ']


def test_c17_r1():
    # [R1/normal] Entrada com caractere de quebra de linha tratada como caractere comum
    assert all_prefixes('a\nb') == ['a', 'a\n', 'a\nb']


def test_c18_r1():
    # [R1/normal] Palavra longa (dez caracteres) gera dez prefixos
    assert all_prefixes('abcdefghij') == ['a', 'ab', 'abc', 'abcd', 'abcde', 'abcdef', 'abcdefg', 'abcdefgh', 'abcdefghi', 'abcdefghij']


def test_c19_r1():
    # [R1/normal] Retorno é uma lista (e não tupla) para entrada normal
    assert all_prefixes('ab') == ['a', 'ab']


def test_c20_r1():
    # [R1/invalida] Entrada None não é string válida e deve levantar TypeError
    with pytest.raises(TypeError):
        all_prefixes(None)


def test_c21_r1():
    # [R1/invalida] Entrada numérica não é string e deve levantar TypeError
    with pytest.raises(TypeError):
        all_prefixes(123)
