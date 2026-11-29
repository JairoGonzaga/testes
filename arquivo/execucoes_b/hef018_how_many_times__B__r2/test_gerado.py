"""Testes gerados pela condição B (agente) para hef018_how_many_times."""

import math

import pytest

from alvo import how_many_times


def test_c1_r1():
    # [R1/normal] String vazia nunca contém a substring não vazia, retorna 0
    assert how_many_times('', 'a') == 0


def test_c2_r1():
    # [R1/normal] Substring de um caractere repetido três vezes conta três ocorrências
    assert how_many_times('aaa', 'a') == 3


def test_c3_r1():
    # [R1/normal] Contagem com sobreposição: 'aa' em 'aaaa' ocorre 3 vezes (posições 0, 1 e 2)
    assert how_many_times('aaaa', 'aa') == 3


def test_c4_r1():
    # [R1/normal] Substring que não aparece na string retorna 0
    assert how_many_times('abc', 'd') == 0


def test_c5_r1():
    # [R1/normal] Substring igual à string inteira ocorre uma vez
    assert how_many_times('abc', 'abc') == 1


def test_c6_r1():
    # [R1/normal] Ocorrências não sobrepostas e distintas são contadas corretamente
    assert how_many_times('abcabcabc', 'abc') == 3


def test_c7_r1():
    # [R1/fronteira] Substring mais longa que a string não pode ocorrer, retorna 0
    assert how_many_times('ab', 'abc') == 0


def test_c8_r1():
    # [R1/fronteira] Substring com um caractere em string de um caractere igual a ele, retorna 1
    assert how_many_times('a', 'a') == 1


def test_c9_r1():
    # [R1/fronteira] Sobreposição máxima com substring de dois caracteres em string de três caracteres idênticos
    assert how_many_times('aaa', 'aa') == 2


def test_c10_r1():
    # [R1/normal] Diferença entre maiúsculas e minúsculas é respeitada na contagem
    assert how_many_times('aAaA', 'a') == 2
