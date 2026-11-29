"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef064_vowels_count."""

import math

import pytest

from alvo import vowels_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: vogais a e i em 'abcde'
    r = vowels_count('abcde')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com maiúsculas e Y final como vogal
    r = vowels_count('ACEDY')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/normal] String vazia, nenhuma vogal
    r = vowels_count('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Apenas uma vogal minúscula
    r = vowels_count('a')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] Apenas uma consoante, sem vogais
    r = vowels_count('b')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] Todas as cinco vogais minúsculas
    r = vowels_count('aeiou')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c7_r1():
    # [R1/normal] Todas as cinco vogais maiúsculas
    r = vowels_count('AEIOU')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/normal] Vogais em caixa mista
    r = vowels_count('aEiOu')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c9_r1():
    # [R1/normal] Somente consoantes, nenhuma vogal
    r = vowels_count('bcdfg')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Vogais repetidas em sequência
    r = vowels_count('aaaa')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c11_r1():
    # [R1/normal] Palavra com várias vogais no meio
    r = vowels_count('banana')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c12_r1():
    # [R1/fronteira] Y no meio da palavra não conta como vogal
    r = vowels_count('yby')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Y no final da palavra conta como vogal
    r = vowels_count('by')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/fronteira] Y no final em maiúscula conta como vogal
    r = vowels_count('BY')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Y como único caractere, no final da palavra
    r = vowels_count('y')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Y no início da palavra não conta como vogal
    r = vowels_count('yes')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/fronteira] Y no final, após vogais, deve contar
    r = vowels_count('aeioy')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c18_r1():
    # [R1/fronteira] Y seguido de caractere não-letra no fim não é final da palavra
    r = vowels_count('ay!')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/normal] Vogal com acento não está na lista de vogais
    r = vowels_count('á')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/normal] Palavra com espaços e pontuação ao redor das letras
    r = vowels_count('hi, you!')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c21_r1():
    # [R1/normal] Palavra longa mista de vogais, consoantes e Y final
    r = vowels_count('Programming')
    assert type(r).__name__ == 'int'
    assert r == 3
