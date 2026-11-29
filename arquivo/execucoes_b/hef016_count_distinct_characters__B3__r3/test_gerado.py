"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef016_count_distinct_characters."""

import math

import pytest

from alvo import count_distinct_characters


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: letras maiúsculas e minúsculas contam como o mesmo caractere
    r = count_distinct_characters('xyzXYZ')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com caracteres repetidos em caixas diferentes
    r = count_distinct_characters('Jerry')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c3_r1():
    # [R1/normal] String com um único caractere
    r = count_distinct_characters('a')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/fronteira] String vazia (limite inferior do tamanho)
    r = count_distinct_characters('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Todos os caracteres iguais, em caixas mistas
    r = count_distinct_characters('aAaA')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Todos os caracteres distintos, sem repetição
    r = count_distinct_characters('abc')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c7_r1():
    # [R1/normal] Par de letras iguais com caixas opostas
    r = count_distinct_characters('Aa')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c8_r1():
    # [R1/normal] Dois caracteres distintos sem variação de caixa
    r = count_distinct_characters('ab')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c9_r1():
    # [R1/normal] Dígitos são caracteres comuns e contam individualmente
    r = count_distinct_characters('1122')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/normal] Espaço é um caractere e conta como distinto
    r = count_distinct_characters('a a')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c11_r1():
    # [R1/normal] Pontuação conta como caractere distinto
    r = count_distinct_characters('a.b,a')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c12_r1():
    # [R1/normal] Letras acentuadas minúsculas e maiúsculas devem ser tratadas sem caixa
    r = count_distinct_characters('ÁáÉé')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c13_r1():
    # [R1/normal] Mistura de letras, dígitos e símbolos repetidos
    r = count_distinct_characters('aA1!a1!')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c14_r1():
    # [R1/fronteira] String de dois caracteres idênticos (limite mínimo de repetição)
    r = count_distinct_characters('zz')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] String de dois caracteres idênticos em maiúsculas
    r = count_distinct_characters('ZZ')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/normal] Palavra com todas as letras iguais em caixas alternadas
    r = count_distinct_characters('AaAaAa')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/normal] Palavra com muitos caracteres repetidos em caixas diferentes
    r = count_distinct_characters('Mississippi')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c18_r1():
    # [R1/normal] String com apenas espaços repetidos
    r = count_distinct_characters('   ')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/normal] Alfabeto minúsculo completo seguido do mesmo alfabeto em maiúsculas
    r = count_distinct_characters('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
    assert type(r).__name__ == 'int'
    assert r == 26
