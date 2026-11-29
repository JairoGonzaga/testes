"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef018_how_many_times."""

import math

import pytest

from alvo import how_many_times


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: string vazia não contém a substring
    r = how_many_times('', 'a')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'a' três vezes em 'aaa'
    r = how_many_times('aaa', 'a')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: sobreposição em 'aaaa' com 'aa'
    r = how_many_times('aaaa', 'aa')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c4_r1():
    # [R1/normal] Substring ausente na string
    r = how_many_times('abc', 'd')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Substring ocorre uma única vez
    r = how_many_times('abcdef', 'cd')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Ocorrências não sobrepostas de 'ab' em 'ababab'
    r = how_many_times('ababab', 'ab')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c7_r1():
    # [R1/normal] Sobreposição com padrão 'aba' em 'ababa'
    r = how_many_times('ababa', 'aba')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c8_r1():
    # [R1/normal] Substring de tamanho 3 com sobreposição em 'aaaaa'
    r = how_many_times('aaaaa', 'aaa')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c9_r1():
    # [R1/normal] Diferença de caixa: 'A' não casa com 'a'
    r = how_many_times('aAaA', 'a')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/normal] Substring igual à string inteira
    r = how_many_times('xyz', 'xyz')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] Substring mais longa que a string: zero ocorrências
    r = how_many_times('ab', 'abc')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] String de um caractere, substring igual a ele
    r = how_many_times('a', 'a')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] String de um caractere, substring diferente
    r = how_many_times('a', 'b')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Ambas vazias: substring vazia na string vazia
    r = how_many_times('', '')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Substring vazia em string não vazia
    r = how_many_times('abc', '')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Sobreposição máxima com padrão de dois caracteres em 'aaa'
    r = how_many_times('aaa', 'aa')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c17_r1():
    # [R1/fronteira] Ocorrência no início e no fim da string
    r = how_many_times('abcab', 'ab')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/fronteira] Substring igual à string de tamanho 2, sem repetição
    r = how_many_times('ab', 'ab')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/normal] Caracteres especiais e espaços como parte da substring
    r = how_many_times('a b a b', ' b')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c20_r1():
    # [R1/normal] Padrão repetido com sobreposição em 'abababa' com 'aba'
    r = how_many_times('abababa', 'aba')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c21_r1():
    # [R1/normal] Caractere único repetido várias vezes com espaços intercalados
    r = how_many_times('a a a', 'a')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c22_r1():
    # [R1/normal] Substring com dígitos em string numérica
    r = how_many_times('1212121', '121')
    assert type(r).__name__ == 'int'
    assert r == 3
