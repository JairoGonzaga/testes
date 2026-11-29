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
    # [R1/normal] Exemplo da docstring: caracteres repetidos contam uma única vez
    r = count_distinct_characters('Jerry')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c3_r1():
    # [R1/normal] String com um único caractere
    r = count_distinct_characters('a')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/fronteira] String vazia (limite inferior do tamanho) deve resultar em zero caracteres distintos
    r = count_distinct_characters('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Todos os caracteres iguais em caixa alta e baixa
    r = count_distinct_characters('aAaAaA')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Todos os caracteres distintos, sem repetição
    r = count_distinct_characters('abcdef')
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c7_r1():
    # [R1/normal] Apenas letras maiúsculas distintas
    r = count_distinct_characters('ABC')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] Apenas letras minúsculas distintas
    r = count_distinct_characters('abc')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c9_r1():
    # [R1/normal] Mesma letra em caixas diferentes entre outras letras
    r = count_distinct_characters('aAbBcC')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c10_r1():
    # [R1/normal] Dígitos são caracteres e contam como distintos
    r = count_distinct_characters('1122334')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c11_r1():
    # [R1/normal] Espaço é um caractere e conta como distinto
    r = count_distinct_characters('a a')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c12_r1():
    # [R1/normal] Pontuação e símbolos contam como caracteres distintos
    r = count_distinct_characters('!!??..')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c13_r1():
    # [R1/normal] Mistura de letras, dígitos e símbolos com repetições
    r = count_distinct_characters('aA1!aA1!')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c14_r1():
    # [R1/normal] String com dois caracteres iguais (limite mínimo de repetição)
    r = count_distinct_characters('aa')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/normal] String com dois caracteres diferentes
    r = count_distinct_characters('ab')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c16_r1():
    # [R1/normal] Caractere acentuado minúsculo e maiúsculo equivalentes
    r = count_distinct_characters('ÁáB')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c17_r1():
    # [R1/normal] Caracteres não ASCII distintos contam separadamente
    r = count_distinct_characters('ção')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c18_r1():
    # [R1/normal] Apenas espaços repetidos contam como um caractere distinto
    r = count_distinct_characters('   ')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/fronteira] Uma única letra repetida várias vezes (limite inferior de distintos = 1)
    r = count_distinct_characters('zzzzzz')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/normal] Letra com caixa trocada na string inteira deve manter contagem igual
    r = count_distinct_characters('HeLLo')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c21_r1():
    # [R1/normal] String com 26 letras distintas do alfabeto inglês em caixa mista
    r = count_distinct_characters('abcdefghijklmnopqrstuvwxyz')
    assert type(r).__name__ == 'int'
    assert r == 26
