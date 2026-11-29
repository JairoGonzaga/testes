"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef014_all_prefixes."""

import math

import pytest

from alvo import all_prefixes


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: string de três caracteres retorna todos os prefixos do menor ao maior
    r = all_prefixes('abc')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'abc']


def test_c2_r1():
    # [R1/normal] String de dois caracteres retorna dois prefixos
    r = all_prefixes('ab')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab']


def test_c3_r1():
    # [R1/normal] String de um único caractere retorna apenas esse caractere
    r = all_prefixes('a')
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c4_r1():
    # [R1/fronteira] String vazia (limite inferior de tamanho)
    r = all_prefixes('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/normal] String com quatro caracteres distintos
    r = all_prefixes('abcd')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'abc', 'abcd']


def test_c6_r1():
    # [R1/normal] String com caracteres repetidos, verifica que prefixos são por posição e não por conteúdo único
    r = all_prefixes('aaa')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'aa', 'aaa']


def test_c7_r1():
    # [R1/normal] String com espaços incluídos como caracteres
    r = all_prefixes('a b')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a ', 'a b']


def test_c8_r1():
    # [R1/normal] String com dígitos
    r = all_prefixes('123')
    assert type(r).__name__ == 'list'
    assert r == ['1', '12', '123']


def test_c9_r1():
    # [R1/normal] String com caracteres acentuados e Unicode
    r = all_prefixes('ção')
    assert type(r).__name__ == 'list'
    assert r == ['ç', 'çã', 'ção']


def test_c10_r1():
    # [R1/normal] String com maiúsculas e minúsculas misturadas
    r = all_prefixes('AbC')
    assert type(r).__name__ == 'list'
    assert r == ['A', 'Ab', 'AbC']


def test_c11_r1():
    # [R1/normal] String com caractere de pontuação
    r = all_prefixes('a.b')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a.', 'a.b']


def test_c12_r1():
    # [R1/fronteira] String de dois caracteres iguais, limite entre prefixos de tamanhos 1 e 2
    r = all_prefixes('xx')
    assert type(r).__name__ == 'list'
    assert r == ['x', 'xx']


def test_c13_r1():
    # [R1/fronteira] Espaço único como string de entrada
    r = all_prefixes(' ')
    assert type(r).__name__ == 'list'
    assert r == [' ']


def test_c14_r1():
    # [R1/normal] String de cinco caracteres, verifica crescimento de cinco prefixos
    r = all_prefixes('hello')
    assert type(r).__name__ == 'list'
    assert r == ['h', 'he', 'hel', 'hell', 'hello']


def test_c15_r1():
    # [R1/normal] String com quebra de linha embutida
    r = all_prefixes('a\nb')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a\n', 'a\nb']


def test_c16_r1():
    # [R1/normal] String com tabulação embutida
    r = all_prefixes('a\tb')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a\t', 'a\tb']


def test_c17_r1():
    # [R1/normal] String de seis caracteres com padrão alternado
    r = all_prefixes('ababab')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'aba', 'abab', 'ababa', 'ababab']


def test_c18_r1():
    # [R1/normal] String com símbolos especiais
    r = all_prefixes('a#$')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a#', 'a#$']


def test_c21_r1():
    # [R1/normal] String com três caracteres com acento e combinação, verifica ordem por posição
    r = all_prefixes('xyz')
    assert type(r).__name__ == 'list'
    assert r == ['x', 'xy', 'xyz']


def test_c22_r1():
    # [R1/normal] String de tamanho intermediário com todos caracteres distintos
    r = all_prefixes('abcdef')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'abc', 'abcd', 'abcde', 'abcdef']
