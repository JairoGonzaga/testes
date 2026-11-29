"""Testes gerados pela condição B2 (agente v2) para hef014_all_prefixes."""

import math

import pytest

from alvo import all_prefixes


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: prefixos de 'abc' do menor para o maior
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_c2_r1():
    # [R1/normal] String de um único caractere retorna apenas ele mesmo
    assert all_prefixes('x') == ['x']


def test_c3_r1():
    # [R1/normal] String de dois caracteres retorna dois prefixos
    assert all_prefixes('ab') == ['a', 'ab']


def test_c4_r1():
    # [R1/normal] String com 4 caracteres distintos gera 4 prefixos na ordem crescente de tamanho
    assert all_prefixes('abcd') == ['a', 'ab', 'abc', 'abcd']


def test_c5_r1():
    # [R1/normal] String com caracteres repetidos mantém prefixos corretos
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_c6_r1():
    # [R1/normal] Prefixos de palavra com letras diferentes
    assert all_prefixes('hello') == ['h', 'he', 'hel', 'hell', 'hello']


def test_c7_r1():
    # [R1/normal] String com espaços é tratada como qualquer caractere
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_c8_r1():
    # [R1/normal] String com dígitos e símbolos
    assert all_prefixes('1-2') == ['1', '1-', '1-2']


def test_c9_r1():
    # [R1/normal] Caracteres acentuados/Unicode são tratados como caracteres individuais
    assert all_prefixes('ação') == ['a', 'aç', 'açã', 'ação']


def test_c10_r1():
    # [R1/normal] Caractere de alinhamento Unicode fora do BMP (emoji) conta como um caractere
    assert all_prefixes('a😀b') == ['a', 'a😀', 'a😀b']


def test_c11_r1():
    # [R1/normal] Diferenciação de maiúsculas e minúsculas é preservada
    assert all_prefixes('AbC') == ['A', 'Ab', 'AbC']


def test_c12_r1():
    # [R1/normal] Número de prefixos é igual ao comprimento da string
    assert all_prefixes('abcdefghij') == ['a', 'ab', 'abc', 'abcd', 'abcde', 'abcdef', 'abcdefg', 'abcdefgh', 'abcdefghi', 'abcdefghij']


def test_c13_r1():
    # [R1/normal] Cada prefixo é estritamente mais longo que o anterior
    assert all_prefixes('xyz') == ['x', 'xy', 'xyz']


def test_c14_r1():
    # [R1/normal] O último elemento é a própria string completa
    assert all_prefixes('prefixo') == ['p', 'pr', 'pre', 'pref', 'prefi', 'prefix', 'prefixo']


def test_c15_r1():
    # [R1/normal] O primeiro elemento é sempre o primeiro caractere
    assert all_prefixes('Zebra') == ['Z', 'Ze', 'Zeb', 'Zebr', 'Zebra']


def test_c16_r1():
    # [R1/fronteira] Fronteira inferior: string vazia retorna lista vazia (nenhum prefixo não-vazio existe)
    assert all_prefixes('') == []


def test_c17_r1():
    # [R1/fronteira] Fronteira: string com dois caracteres iguais
    assert all_prefixes('zz') == ['z', 'zz']


def test_c18_r1():
    # [R1/fronteira] Fronteira: string de tamanho 3 gera exatamente 3 prefixos
    assert all_prefixes('cat') == ['c', 'ca', 'cat']


def test_c19_r1():
    # [R1/fronteira] Fronteira: espaço único é um prefixo válido
    assert all_prefixes(' ') == [' ']


def test_c20_r1():
    # [R1/normal] Prefixos de string com pontuação
    assert all_prefixes('a.b') == ['a', 'a.', 'a.b']


def test_c21_r1():
    # [R1/normal] Prefixos de string com quebra de linha
    assert all_prefixes('a\nb') == ['a', 'a\n', 'a\nb']


def test_c22_r1():
    # [R1/invalida] Entrada não-string (None) não é um valor válido segundo a assinatura
    with pytest.raises(TypeError):
        all_prefixes(None)
