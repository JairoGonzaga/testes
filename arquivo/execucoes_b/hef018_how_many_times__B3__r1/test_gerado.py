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
    # [R1/normal] Exemplo da docstring: substring de um caractere em 'aaa' com sobreposição
    r = how_many_times('aaa', 'a')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: substring de dois caracteres com sobreposição em 'aaaa'
    r = how_many_times('aaaa', 'aa')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c4_r1():
    # [R1/normal] Substring não presente na string
    r = how_many_times('abcdef', 'xyz')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Substring ocorre uma única vez no meio da string
    r = how_many_times('abcdef', 'cd')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Substring ocorre no início e no fim, sem sobreposição
    r = how_many_times('abcab', 'ab')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c7_r1():
    # [R1/normal] Ocorrências sobrepostas de padrão 'aba' em 'ababa'
    r = how_many_times('ababa', 'aba')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c8_r1():
    # [R1/normal] Substring de três caracteres com sobreposição total em string repetitiva
    r = how_many_times('aaaaa', 'aaa')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c9_r1():
    # [R1/normal] Substring igual à string inteira
    r = how_many_times('abc', 'abc')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c10_r1():
    # [R1/normal] Substring com caracteres distintos repetida sem sobreposição
    r = how_many_times('xyxyxy', 'xy')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c11_r1():
    # [R1/fronteira] Substring mais longa que a string deve resultar em zero ocorrências
    r = how_many_times('ab', 'abc')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] String de um único caractere igual à substring
    r = how_many_times('a', 'a')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] String de um único caractere diferente da substring
    r = how_many_times('a', 'b')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Substring de tamanho igual ao da string, mas diferente
    r = how_many_times('abc', 'abd')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Duas ocorrências sobrepostas no limite mínimo de tamanho de string para sobreposição
    r = how_many_times('aaa', 'aa')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c16_r1():
    # [R1/fronteira] Substring vazia em string não vazia (fronteira do argumento substring)
    r = how_many_times('abc', '')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] Ambas as entradas vazias
    r = how_many_times('', '')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/normal] Diferença de maiúsculas e minúsculas não deve casar
    r = how_many_times('AaAa', 'aa')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/normal] Caracteres não alfabéticos (espaços e dígitos) contados como qualquer caractere
    r = how_many_times('1 1 1', '1 ')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c20_r1():
    # [R1/normal] Substring com sobreposição parcial em padrão de tamanho 4
    r = how_many_times('abababab', 'abab')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c21_r1():
    # [R1/normal] Substring presente apenas uma vez no fim da string
    r = how_many_times('hello world', 'world')
    assert type(r).__name__ == 'int'
    assert r == 1
