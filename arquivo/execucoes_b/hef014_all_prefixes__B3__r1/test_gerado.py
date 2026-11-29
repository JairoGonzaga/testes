"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef014_all_prefixes."""

import math

import pytest

from alvo import all_prefixes


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: string de três caracteres retorna os prefixos do menor ao maior
    r = all_prefixes('abc')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'abc']


def test_c2_r1():
    # [R1/normal] String de dois caracteres
    r = all_prefixes('ab')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab']


def test_c3_r1():
    # [R1/normal] String de quatro caracteres
    r = all_prefixes('abcd')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'abc', 'abcd']


def test_c4_r1():
    # [R1/normal] String de cinco caracteres com letras distintas
    r = all_prefixes('hello')
    assert type(r).__name__ == 'list'
    assert r == ['h', 'he', 'hel', 'hell', 'hello']


def test_c5_r1():
    # [R1/normal] String com caracteres repetidos, os prefixos devem ser preservados como estão
    r = all_prefixes('aaa')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'aa', 'aaa']


def test_c6_r1():
    # [R1/normal] String com dígitos
    r = all_prefixes('123')
    assert type(r).__name__ == 'list'
    assert r == ['1', '12', '123']


def test_c7_r1():
    # [R1/normal] String com espaços internos, espaços contam como caracteres
    r = all_prefixes('a b')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a ', 'a b']


def test_c8_r1():
    # [R1/normal] String com caracteres especiais
    r = all_prefixes('a-b')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a-', 'a-b']


def test_c9_r1():
    # [R1/normal] String com letras maiúsculas e minúsculas, diferenciando-as
    r = all_prefixes('AbC')
    assert type(r).__name__ == 'list'
    assert r == ['A', 'Ab', 'AbC']


def test_c10_r1():
    # [R1/normal] String com caractere acentuado (Unicode)
    r = all_prefixes('áb')
    assert type(r).__name__ == 'list'
    assert r == ['á', 'áb']


def test_c11_r1():
    # [R1/fronteira] Limite inferior: string vazia, nenhum prefixo não vazio existe
    r = all_prefixes('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Limite inferior: string de um único caractere, único prefixo é o próprio caractere
    r = all_prefixes('x')
    assert type(r).__name__ == 'list'
    assert r == ['x']


def test_c13_r1():
    # [R1/fronteira] Logo acima do limite: string de dois caracteres
    r = all_prefixes('xy')
    assert type(r).__name__ == 'list'
    assert r == ['x', 'xy']


def test_c14_r1():
    # [R1/fronteira] Espaço único como string de entrada
    r = all_prefixes(' ')
    assert type(r).__name__ == 'list'
    assert r == [' ']


def test_c15_r1():
    # [R1/fronteira] String com dois caracteres iguais, prefixos de tamanho 1 e 2
    r = all_prefixes('zz')
    assert type(r).__name__ == 'list'
    assert r == ['z', 'zz']


def test_c16_r1():
    # [R1/fronteira] String longa de 10 caracteres, verifica o número de prefixos e a ordem
    r = all_prefixes('abcdefghij')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'abc', 'abcd', 'abcde', 'abcdef', 'abcdefg', 'abcdefgh', 'abcdefghi', 'abcdefghij']


def test_c17_r1():
    # [R1/fronteira] Caractere de nova linha como parte da string
    r = all_prefixes('a\nb')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a\n', 'a\nb']


def test_c18_r1():
    # [R1/fronteira] Tab como parte da string
    r = all_prefixes('a\tb')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a\t', 'a\tb']


def test_c19_r1():
    # [R1/normal] Palavra comum em português
    r = all_prefixes('casa')
    assert type(r).__name__ == 'list'
    assert r == ['c', 'ca', 'cas', 'casa']


def test_c20_r1():
    # [R1/normal] Sequência numérica e letras misturadas
    r = all_prefixes('a1b2')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a1', 'a1b', 'a1b2']


def test_c21_r1():
    # [R1/normal] String com caractere de pontuação no meio
    r = all_prefixes('ab.c')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'ab.', 'ab.c']
