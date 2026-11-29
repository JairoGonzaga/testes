"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef016_count_distinct_characters."""

import math

import pytest

from alvo import count_distinct_characters


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: letras maiúsculas e minúsculas contam como o mesmo caractere (xyzXYZ tem 3 distintos)
    r = count_distinct_characters('xyzXYZ')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'Jerry' tem 4 caracteres distintos ignorando caixa (j, e, r, y)
    r = count_distinct_characters('Jerry')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c3_r1():
    # [R1/fronteira] String vazia não contém caracteres, resultado esperado 0
    r = count_distinct_characters('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/fronteira] String com um único caractere
    r = count_distinct_characters('a')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/fronteira] Um único caractere maiúsculo, deve ser normalizado igualmente
    r = count_distinct_characters('A')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Todos os caracteres iguais, com caixas mistas
    r = count_distinct_characters('aAaAaA')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] Todos os caracteres distintos e minúsculos
    r = count_distinct_characters('abc')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] Todos os caracteres distintos, mistura de caixa que não colapsa nenhum par
    r = count_distinct_characters('abCDe')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c9_r1():
    # [R1/normal] Par de letras iguais em caixas diferentes deve contar uma vez
    r = count_distinct_characters('aA')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c10_r1():
    # [R1/normal] Caracteres repetidos em posições não consecutivas
    r = count_distinct_characters('abcabc')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c11_r1():
    # [R1/normal] Espaços são caracteres e contam como distintos
    r = count_distinct_characters('a b')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c12_r1():
    # [R1/normal] Dígitos são caracteres e contam como distintos
    r = count_distinct_characters('1212')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c13_r1():
    # [R1/normal] Pontuação é contada como caractere distinto
    r = count_distinct_characters('a.a,a!')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c14_r1():
    # [R1/normal] Caracteres não ASCII são contados como distintos
    r = count_distinct_characters('áÁéé')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c15_r1():
    # [R1/normal] Espaço em branco e tabulação são caracteres distintos
    r = count_distinct_characters(' \t ')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c16_r1():
    # [R1/normal] String com caracteres repetidos apenas em caixas diferentes e dígitos
    r = count_distinct_characters('Aa1A1a')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c17_r1():
    # [R1/fronteira] Duas letras distintas, menor número de distintos maior que um
    r = count_distinct_characters('ab')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/fronteira] Dois caracteres iguais na mesma caixa
    r = count_distinct_characters('zz')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/normal] Palavra com muitas repetições de letras maiúsculas e minúsculas
    r = count_distinct_characters('Mississippi')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c20_r1():
    # [R1/normal] Frase curta com espaços e caixa mista
    r = count_distinct_characters('Hello World')
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c23_r1():
    # [R1/normal] String longa com alfabeto completo em caixa mista, esperado 26 distintos
    r = count_distinct_characters('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
    assert type(r).__name__ == 'int'
    assert r == 26


def test_c24_r1():
    # [R1/normal] Caracteres de sinal e letras misturadas
    r = count_distinct_characters('+-+-A')
    assert type(r).__name__ == 'int'
    assert r == 3
