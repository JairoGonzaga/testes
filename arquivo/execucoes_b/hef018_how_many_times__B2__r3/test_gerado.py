"""Testes gerados pela condição B2 (agente v2) para hef018_how_many_times."""

import math

import pytest

from alvo import how_many_times


def test_c1_r1():
    # [R1/normal] String vazia nunca contém a substring não vazia: retorna 0
    assert how_many_times('', 'a') == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'aaa' contém 'a' três vezes
    assert how_many_times('aaa', 'a') == 3


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'aaaa' com 'aa' conta sobreposições (posições 0,1,2)
    assert how_many_times('aaaa', 'aa') == 3


def test_c4_r1():
    # [R1/normal] Substring não presente na string retorna 0
    assert how_many_times('abcdef', 'xyz') == 0


def test_c5_r1():
    # [R1/normal] Substring ocorre exatamente uma vez
    assert how_many_times('hello world', 'world') == 1


def test_c6_r1():
    # [R1/normal] Ocorrências não sobrepostas de 'ab' em 'ababab' são contadas (3 vezes)
    assert how_many_times('ababab', 'ab') == 3


def test_c7_r1():
    # [R1/normal] Sobreposição com padrão 'aba' em 'ababa' retorna 2
    assert how_many_times('ababa', 'aba') == 2


def test_c8_r1():
    # [R1/normal] Sobreposição 'aa' em 'aaaaa' (5 caracteres) conta 4 posições
    assert how_many_times('aaaaa', 'aa') == 4


def test_c9_r1():
    # [R1/normal] Substring igual à string inteira retorna 1
    assert how_many_times('abc', 'abc') == 1


def test_c10_r1():
    # [R1/fronteira] Substring mais longa que a string retorna 0
    assert how_many_times('ab', 'abc') == 0


def test_c11_r1():
    # [R1/fronteira] Uma única ocorrência no início da string
    assert how_many_times('abcd', 'ab') == 1


def test_c12_r1():
    # [R1/fronteira] Uma única ocorrência no final da string
    assert how_many_times('abcd', 'cd') == 1


def test_c13_r1():
    # [R1/fronteira] Um único caractere na string com a mesma substring de um caractere
    assert how_many_times('a', 'a') == 1


def test_c14_r1():
    # [R1/fronteira] Um único caractere diferente da substring retorna 0
    assert how_many_times('a', 'b') == 0


def test_c15_r1():
    # [R1/normal] Diferença de maiúsculas/minúsculas: a busca é sensível a caixa
    assert how_many_times('AaAa', 'a') == 2


def test_c16_r1():
    # [R1/normal] Substring com espaço é contada corretamente
    assert how_many_times('a a a', ' ') == 2


def test_c17_r1():
    # [R1/normal] Sobreposição com padrão de três caracteres 'aaa' em 'aaaaa' retorna 3
    assert how_many_times('aaaaa', 'aaa') == 3


def test_c18_r1():
    # [R1/normal] Caracteres repetidos com substring de dois caracteres distintos sobrepostos em 'abcabcab'
    assert how_many_times('abcabcab', 'cab') == 2


def test_c19_r1():
    # [R1/normal] Substring com caracteres especiais e ocorrências sobrepostas
    assert how_many_times('a.a.a', 'a.') == 2


def test_c20_r1():
    # [R1/normal] String longa com muitas sobreposições de 'aa' (10 caracteres)
    assert how_many_times('aaaaaaaaaa', 'aa') == 9


def test_c21_r1():
    # [R1/normal] Substring vazia: convenção não definida pelas regras, portanto não testada
    with pytest.raises(ValueError):
        how_many_times('abc', '')
