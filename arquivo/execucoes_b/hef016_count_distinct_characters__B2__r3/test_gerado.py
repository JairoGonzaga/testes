"""Testes gerados pela condição B2 (agente v2) para hef016_count_distinct_characters."""

import math

import pytest

from alvo import count_distinct_characters


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: letras maiúsculas e minúsculas contam como o mesmo caractere (xyzXYZ tem 3 distintos)
    assert count_distinct_characters('xyzXYZ') == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'Jerry' tem J, e, r, y (r aparece duas vezes)
    assert count_distinct_characters('Jerry') == 4


def test_c3_r1():
    # [R1/fronteira] String vazia não possui caracteres distintos
    assert count_distinct_characters('') == 0


def test_c4_r1():
    # [R1/fronteira] Um único caractere resulta em 1
    assert count_distinct_characters('a') == 1


def test_c5_r1():
    # [R1/fronteira] Um único caractere maiúsculo resulta em 1
    assert count_distinct_characters('A') == 1


def test_c6_r1():
    # [R1/fronteira] Dois caracteres iguais em caixas diferentes contam como 1
    assert count_distinct_characters('aA') == 1


def test_c7_r1():
    # [R1/fronteira] Dois caracteres distintos resultam em 2
    assert count_distinct_characters('ab') == 2


def test_c8_r1():
    # [R1/normal] Todos os caracteres repetidos em string com uma só letra distinta
    assert count_distinct_characters('aaaaaa') == 1


def test_c9_r1():
    # [R1/normal] Todas as letras do alfabeto minúsculo, sem repetição, resultam em 26
    assert count_distinct_characters('abcdefghijklmnopqrstuvwxyz') == 26


def test_c10_r1():
    # [R1/normal] Alfabeto completo em maiúsculas e minúsculas misturadas conta cada letra uma vez (26)
    assert count_distinct_characters('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ') == 26


def test_c11_r1():
    # [R1/normal] Alfabeto em maiúsculas repetido não altera a contagem (26)
    assert count_distinct_characters('ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ') == 26


def test_c12_r1():
    # [R1/normal] Espaços são caracteres e contam como distintos
    assert count_distinct_characters('a b') == 3


def test_c13_r1():
    # [R1/normal] Espaços repetidos contam como um único caractere distinto
    assert count_distinct_characters('   ') == 1


def test_c14_r1():
    # [R1/normal] Dígitos são caracteres distintos
    assert count_distinct_characters('112233') == 3


def test_c15_r1():
    # [R1/normal] Pontuação é contada como caractere comum
    assert count_distinct_characters('!!??..') == 3


def test_c16_r1():
    # [R1/normal] Mistura de letras, dígitos e símbolos: a, 1, !, A (a e A são o mesmo) resulta em 3
    assert count_distinct_characters('a1!A') == 3


def test_c17_r1():
    # [R1/normal] Caracteres acentuados em maiúsculas e minúsculas contam como um só (é e É)
    assert count_distinct_characters('éÉ') == 1


def test_c18_r1():
    # [R1/normal] Caracteres não latinos distintos são contados individualmente
    assert count_distinct_characters('ОЖ') == 2


def test_c19_r1():
    # [R1/normal] String longa com muitas repetições de poucos caracteres distintos
    assert count_distinct_characters('abcABCabcABCxyzXYZ') == 6


def test_c20_r1():
    # [R1/normal] Palavra com letras repetidas em caixas mistas: Mississippi tem M,i,s,p (4)
    assert count_distinct_characters('Mississippi') == 4


def test_c21_r1():
    # [R1/normal] Palíndromo com letras repetidas: racecar tem r,a,c,e (4)
    assert count_distinct_characters('racecar') == 4


def test_c22_r1():
    # [R1/fronteira] Caractere de espaço versus string vazia: string com apenas um espaço conta 1
    assert count_distinct_characters(' ') == 1


def test_c23_r1():
    # [R1/invalida] Entrada que não é string (inteiro) não é aceita pela assinatura
    with pytest.raises(TypeError):
        count_distinct_characters(123)


def test_c24_r1():
    # [R1/invalida] Entrada None não é uma string
    with pytest.raises(TypeError):
        count_distinct_characters(None)
