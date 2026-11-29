"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef018_how_many_times."""

import math

import pytest

from alvo import how_many_times


def test_c1_r1():
    # [R1/normal] string vazia sem ocorrências da substring
    r = how_many_times('', 'a')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] substring simples não presente na string
    r = how_many_times('abc', 'z')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] substring única de um caractere ocorre uma vez
    r = how_many_times('abc', 'b')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/normal] caractere repetido três vezes (exemplo da docstring)
    r = how_many_times('aaa', 'a')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c5_r1():
    # [R1/normal] substring de dois caracteres com sobreposição (exemplo da docstring)
    r = how_many_times('aaaa', 'aa')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c6_r1():
    # [R1/normal] ocorrências sobrepostas de padrão 'aba' em 'ababa'
    r = how_many_times('ababa', 'aba')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c7_r1():
    # [R1/normal] ocorrências não sobrepostas de substring em string mista
    r = how_many_times('abcabcabc', 'abc')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] substring com dois caracteres ocorre uma única vez
    r = how_many_times('hello world', 'wo')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/normal] substring igual à string inteira ocorre uma vez
    r = how_many_times('xyz', 'xyz')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c10_r1():
    # [R1/normal] substring maior que a string não ocorre
    r = how_many_times('ab', 'abc')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] substring de comprimento 2 sobreposta cinco vezes em string de 6 caracteres
    r = how_many_times('aaaaaa', 'aa')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c12_r1():
    # [R1/normal] diferenciação de maiúsculas e minúsculas na busca
    r = how_many_times('aAaA', 'a')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c13_r1():
    # [R1/normal] substring com espaço no meio da string
    r = how_many_times('a b a b', ' b')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/fronteira] string de tamanho 1 com a mesma substring de um caractere
    r = how_many_times('a', 'a')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] string de tamanho 1 com substring diferente
    r = how_many_times('a', 'b')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] string de tamanho 2 com substring de tamanho 2 idêntica
    r = how_many_times('ab', 'ab')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/fronteira] substring vazia sobre string não vazia
    r = how_many_times('abc', '')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/fronteira] ocorrência sobreposta no início e no fim da string
    r = how_many_times('abca', 'a')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c19_r1():
    # [R1/fronteira] substring ocorre apenas no final da string
    r = how_many_times('xxxy', 'y')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/fronteira] substring de comprimento 3 sobreposta em string de comprimento 5
    r = how_many_times('aaaaa', 'aaa')
    assert type(r).__name__ == 'int'
    assert r == 3
