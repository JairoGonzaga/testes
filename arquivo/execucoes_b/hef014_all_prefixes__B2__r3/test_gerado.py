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
    # [R1/normal] Palavra com uma única letra retorna apenas ela mesma
    assert all_prefixes('a') == ['a']


def test_c5_r1():
    # [R1/fronteira] String vazia não possui prefixos não vazios; retorna lista vazia
    assert all_prefixes('') == []


def test_c6_r1():
    # [R1/normal] Caracteres repetidos são tratados como prefixos distintos por posição
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_c7_r1():
    # [R1/normal] Espaços são caracteres comuns e geram prefixos normalmente
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_c8_r1():
    # [R1/normal] Dígitos são tratados como caracteres comuns
    assert all_prefixes('123') == ['1', '12', '123']


def test_c9_r1():
    # [R1/normal] Símbolos de pontuação são tratados como caracteres comuns
    assert all_prefixes('a.b') == ['a', 'a.', 'a.b']


def test_c10_r1():
    # [R1/normal] Caracteres acentuados e Unicode são preservados nos prefixos
    assert all_prefixes('çã') == ['ç', 'çã']


def test_c11_r1():
    # [R1/normal] Letras maiúsculas e minúsculas são preservadas sem alteração
    assert all_prefixes('AbC') == ['A', 'Ab', 'AbC']


def test_c12_r1():
    # [R1/normal] Primeiro elemento é sempre o primeiro caractere da entrada
    assert all_prefixes('xyz') == ['x', 'xy', 'xyz']


def test_c13_r1():
    # [R1/normal] Último elemento é sempre a string completa
    assert all_prefixes('mundo') == ['m', 'mu', 'mun', 'mund', 'mundo']


def test_c14_r1():
    # [R1/normal] Número de prefixos é igual ao comprimento da entrada (caso de 10 caracteres)
    assert all_prefixes('abcdefghij') == ['a', 'ab', 'abc', 'abcd', 'abcde', 'abcdef', 'abcdefg', 'abcdefgh', 'abcdefghi', 'abcdefghij']


def test_c15_r1():
    # [R1/normal] Prefixos de uma palavra com caracteres distintos ordenados por tamanho
    assert all_prefixes('python') == ['p', 'py', 'pyt', 'pyth', 'pytho', 'python']


def test_c16_r1():
    # [R1/normal] Entrada com espaço no início preserva o espaço como primeiro prefixo
    assert all_prefixes(' ab') == [' ', ' a', ' ab']


def test_c17_r1():
    # [R1/normal] Entrada com caractere de nova linha é tratada como caractere comum
    assert all_prefixes('a\nb') == ['a', 'a\n', 'a\nb']


def test_c18_r1():
    # [R1/normal] Cada prefixo é estritamente maior que o anterior (duas letras iguais no início)
    assert all_prefixes('aa') == ['a', 'aa']


def test_c19_r1():
    # [R1/normal] Palavra de três letras com caracteres todos distintos
    assert all_prefixes('xyz') == ['x', 'xy', 'xyz']


def test_c20_r1():
    # [R1/normal] Palavra longa de 20 caracteres gera exatamente 20 prefixos
    assert all_prefixes('abcdefghijklmnopqrst') == ['a', 'ab', 'abc', 'abcd', 'abcde', 'abcdef', 'abcdefg', 'abcdefgh', 'abcdefghi', 'abcdefghij', 'abcdefghijk', 'abcdefghijkl', 'abcdefghijklm', 'abcdefghijklmn', 'abcdefghijklmno', 'abcdefghijklmnop', 'abcdefghijklmnopq', 'abcdefghijklmnopqr', 'abcdefghijklmnopqrs', 'abcdefghijklmnopqrst']
