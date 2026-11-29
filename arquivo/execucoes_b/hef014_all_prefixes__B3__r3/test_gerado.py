"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef014_all_prefixes."""

import math

import pytest

from alvo import all_prefixes


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: prefixos de 'abc' do menor ao maior
    r = all_prefixes('abc')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'abc']


def test_c2_r1():
    # [R1/normal] String de dois caracteres
    r = all_prefixes('ab')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab']


def test_c3_r1():
    # [R1/normal] String de um único caractere
    r = all_prefixes('x')
    assert type(r).__name__ == 'list'
    assert r == ['x']


def test_c4_r1():
    # [R1/fronteira] String vazia (limite inferior de tamanho)
    r = all_prefixes('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/normal] Quatro caracteres distintos
    r = all_prefixes('abcd')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'abc', 'abcd']


def test_c6_r1():
    # [R1/normal] Caracteres repetidos devem gerar prefixos repetidos
    r = all_prefixes('aaa')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'aa', 'aaa']


def test_c7_r1():
    # [R1/normal] Dígitos como caracteres
    r = all_prefixes('123')
    assert type(r).__name__ == 'list'
    assert r == ['1', '12', '123']


def test_c8_r1():
    # [R1/normal] Espaços incluídos na string
    r = all_prefixes('a b')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a ', 'a b']


def test_c9_r1():
    # [R1/normal] Caracteres especiais
    r = all_prefixes('!?')
    assert type(r).__name__ == 'list'
    assert r == ['!', '!?']


def test_c10_r1():
    # [R1/normal] Letras maiúsculas e minúsculas misturadas
    r = all_prefixes('aB')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'aB']


def test_c11_r1():
    # [R1/normal] Caractere acentuado (unicode)
    r = all_prefixes('é1')
    assert type(r).__name__ == 'list'
    assert r == ['é', 'é1']


def test_c12_r1():
    # [R1/normal] Cinco caracteres para verificar ordenação crescente
    r = all_prefixes('hello')
    assert type(r).__name__ == 'list'
    assert r == ['h', 'he', 'hel', 'hell', 'hello']


def test_c13_r1():
    # [R1/normal] Palavra curta com caracteres variados
    r = all_prefixes('ab1')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'ab1']


def test_c14_r1():
    # [R1/fronteira] Espaço único como string (menor string não vazia)
    r = all_prefixes(' ')
    assert type(r).__name__ == 'list'
    assert r == [' ']


def test_c15_r1():
    # [R1/normal] Espaço no início da string
    r = all_prefixes(' ab')
    assert type(r).__name__ == 'list'
    assert r == [' ', ' a', ' ab']


def test_c16_r1():
    # [R1/normal] Espaço no final da string
    r = all_prefixes('ab ')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'ab ']


def test_c17_r1():
    # [R1/normal] Sequência com caracteres não alfanuméricos variados
    r = all_prefixes('a-b_c')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a-', 'a-b', 'a-b_', 'a-b_c']


def test_c18_r1():
    # [R1/normal] Duas letras iguais
    r = all_prefixes('zz')
    assert type(r).__name__ == 'list'
    assert r == ['z', 'zz']


def test_c19_r1():
    # [R1/normal] Seis caracteres para checar o número de prefixos
    r = all_prefixes('abcdef')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab', 'abc', 'abcd', 'abcde', 'abcdef']


def test_c20_r1():
    # [R1/normal] Caractere de tabulação dentro da string
    r = all_prefixes('a\tb')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a\t', 'a\tb']


def test_c21_r1():
    # [R1/normal] Caracteres de quebra de linha
    r = all_prefixes('a\nb')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'a\n', 'a\nb']


def test_c22_r1():
    # [R1/normal] String de três caracteres com maiúsculas
    r = all_prefixes('ABC')
    assert type(r).__name__ == 'list'
    assert r == ['A', 'AB', 'ABC']
