"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef158_find_max."""

import math

import pytest

from alvo import find_max


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: 'string' tem mais caracteres únicos (6) que 'name' (4) e 'of' (2)
    r = find_max(['name', 'of', 'string'])
    assert type(r).__name__ == 'str'
    assert r == 'string'


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: 'name' e 'enam' empatam com 4 caracteres únicos; 'enam' vem primeiro lexicograficamente
    r = find_max(['name', 'enam', 'game'])
    assert type(r).__name__ == 'str'
    assert r == 'enam'


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: 'aaaaaaa' tem 1 caractere único, maior que 'bb' e 'cc' com 1 cada, empatados; deve retornar 'aaaaaaa'
    r = find_max(['aaaaaaa', 'bb', 'cc'])
    assert type(r).__name__ == 'str'
    assert r == 'aaaaaaa'


def test_c4_r1():
    # [R1/normal] Palavra única na lista deve ser retornada
    r = find_max(['abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c5_r1():
    # [R1/normal] Palavra com mais caracteres únicos aparece no meio da lista
    r = find_max(['ab', 'abcd', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abcd'


def test_c6_r1():
    # [R1/normal] Palavra com mais caracteres únicos aparece no final da lista
    r = find_max(['a', 'bb', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c7_r1():
    # [R1/normal] Empate entre duas palavras: deve vencer a de ordem lexicográfica menor, independente da posição
    r = find_max(['zeta', 'alfa'])
    assert type(r).__name__ == 'str'
    assert r == 'zeta'


def test_c8_r1():
    # [R1/normal] Empate com três palavras: a lexicograficamente menor entre as empatadas deve ser retornada
    r = find_max(['cba', 'abc', 'bca'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c9_r1():
    # [R1/normal] Caracteres repetidos não contam: 'aabbcc' tem 3 únicos, 'xyz' tem 3 únicos, empate; 'aabbcc' é lexicograficamente menor
    r = find_max(['xyz', 'aabbcc'])
    assert type(r).__name__ == 'str'
    assert r == 'aabbcc'


def test_c10_r1():
    # [R1/normal] Contagem de caracteres únicos é sensível a maiúsculas/minúsculas: 'Aa' tem 2 únicos, 'ab' tem 2 únicos, empate; 'Aa' é lexicograficamente menor
    r = find_max(['ab', 'Aa'])
    assert type(r).__name__ == 'str'
    assert r == 'Aa'


def test_c11_r1():
    # [R1/normal] Ordem lexicográfica entre strings com prefixo comum: 'ab' vem antes de 'abc' na ordem lexicográfica, mas 'abc' tem mais únicos
    r = find_max(['ab', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c12_r1():
    # [R1/normal] Empate de caracteres únicos em que a palavra lexicograficamente menor aparece por último na lista
    r = find_max(['bcd', 'abd', 'cde'])
    assert type(r).__name__ == 'str'
    assert r == 'abd'


def test_c13_r1():
    # [R1/fronteira] Lista com dois elementos, o de maior contagem na segunda posição
    r = find_max(['aa', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c14_r1():
    # [R1/fronteira] Todas as palavras com mesma contagem de únicos e iguais entre si (duplicatas): retorna a mesma palavra
    r = find_max(['ab', 'ab', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c15_r1():
    # [R1/fronteira] Palavra com um único caractere distinto repetido muitas vezes versus palavra com dois caracteres únicos
    r = find_max(['aaaa', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c16_r1():
    # [R1/fronteira] Palavras de tamanho um: todas com 1 único, retorna a lexicograficamente menor
    r = find_max(['c', 'a', 'b'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c17_r1():
    # [R1/fronteira] Palavra vazia como elemento: contagem zero não deve vencer palavra não vazia
    r = find_max(['', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c18_r1():
    # [R1/fronteira] Lista contendo somente uma palavra vazia: deve retornar a string vazia
    r = find_max([''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c19_r1():
    # [R1/fronteira] Palavra com todos os caracteres possíveis do alfabeto minúsculo versus palavra curta com muitas repetições
    r = find_max(['abcdefghijklmnopqrstuvwxyz', 'zzzzzzzzzzzz'])
    assert type(r).__name__ == 'str'
    assert r == 'abcdefghijklmnopqrstuvwxyz'


def test_c20_r1():
    # [R1/fronteira] Empate em que as palavras diferem apenas no último caractere: vence a menor lexicograficamente
    r = find_max(['abd', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c21_r1():
    # [R1/invalida] Lista vazia: nenhuma palavra para escolher; regras não definem o retorno, por isso o caso fica para verificação de comportamento sem expectativa fixa
    r = find_max([])
    assert type(r).__name__ == 'str'
    assert r == ''
