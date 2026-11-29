"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef158_find_max."""

import math

import pytest

from alvo import find_max


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'string' tem mais caracteres únicos (6) que 'name' e 'of'
    r = find_max(['name', 'of', 'string'])
    assert type(r).__name__ == 'str'
    assert r == 'string'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'name' e 'enam' empatam com 4 únicos; 'enam' vem antes lexicograficamente
    r = find_max(['name', 'enam', 'game'])
    assert type(r).__name__ == 'str'
    assert r == 'enam'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'aaaaaaa' tem 1 caractere único, maior que 'bb' e 'cc' (1 cada)? Empate em 1; 'aaaaaaa' vem primeiro lexicograficamente
    r = find_max(['aaaaaaa', 'bb', 'cc'])
    assert type(r).__name__ == 'str'
    assert r == 'aaaaaaa'


def test_c4_r1():
    # [R1/normal] Lista com um único elemento deve retornar esse elemento
    r = find_max(['abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c5_r1():
    # [R1/normal] Palavra com mais caracteres únicos vence mesmo estando no meio da lista
    r = find_max(['ab', 'abcd', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abcd'


def test_c6_r1():
    # [R1/normal] Caracteres repetidos não contam: 'aaaa' (1 único) perde para 'abc' (3 únicos)
    r = find_max(['aaaa', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c7_r1():
    # [R1/normal] Empate em número de únicos: deve vencer a ordem lexicográfica (ex.: 'ab' antes de 'ba')
    r = find_max(['ba', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c8_r1():
    # [R1/normal] Empate com três palavras: retorna a menor lexicograficamente entre as empatadas
    r = find_max(['zyx', 'bca', 'cab', 'aa'])
    assert type(r).__name__ == 'str'
    assert r == 'bca'


def test_c9_r1():
    # [R1/normal] Ordem lexicográfica considera letras maiúsculas antes de minúsculas (código ASCII): 'B' < 'a'
    r = find_max(['a', 'B'])
    assert type(r).__name__ == 'str'
    assert r == 'B'


def test_c10_r1():
    # [R1/normal] Palavra idêntica repetida em posições diferentes não altera o resultado
    r = find_max(['xy', 'xy', 'x'])
    assert type(r).__name__ == 'str'
    assert r == 'xy'


def test_c11_r1():
    # [R1/normal] Todos os caracteres da palavra vencedora são distintos; demais têm repetições
    r = find_max(['hello', 'world', 'python'])
    assert type(r).__name__ == 'str'
    assert r == 'python'


def test_c12_r1():
    # [R1/normal] Palavras com símbolos e dígitos: contam como caracteres distintos
    r = find_max(['a1!', 'aaa', 'a1'])
    assert type(r).__name__ == 'str'
    assert r == 'a1!'


def test_c13_r1():
    # [R1/fronteira] Lista com uma única palavra vazia: palavra vazia tem 0 caracteres únicos
    r = find_max([''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/fronteira] Palavra vazia entre não vazias: nunca deve vencer uma palavra com pelo menos 1 caractere
    r = find_max(['', 'a', ''])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c15_r1():
    # [R1/fronteira] Duas palavras com 1 caractere único cada: menor lexicograficamente vence
    r = find_max(['b', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c16_r1():
    # [R1/fronteira] Palavra de um caractere contra palavra de dois caracteres distintos
    r = find_max(['z', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c17_r1():
    # [R1/fronteira] Diferença de exatamente um caractere único decide o resultado (2 vs 3)
    r = find_max(['abb', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c18_r1():
    # [R1/fronteira] Prefixo empata em únicos: a palavra mais curta, sendo prefixo, vem primeiro lexicograficamente
    r = find_max(['abc', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c19_r1():
    # [R1/invalida] Lista vazia: entrada sem palavras, fora do domínio definido pelas regras
    r = find_max([])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c22_r1():
    # [R1/normal] Muitas palavras com mesmo número de únicos: vence a lexicograficamente menor
    r = find_max(['dcba', 'abcd', 'cdab', 'bacd'])
    assert type(r).__name__ == 'str'
    assert r == 'abcd'
