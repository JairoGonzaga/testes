"""Testes gerados pela condição B2 (agente v2) para hef106_f."""

import math

import pytest

from alvo import f


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=5 gera [1, 2, 6, 24, 15]
    assert f(5) == [1, 2, 6, 24, 15]


def test_c2_r1():
    # [R1/fronteira] n=0 retorna lista vazia (tamanho n)
    assert f(0) == []


def test_c3_r1():
    # [R1/fronteira] n=1: índice 1 é ímpar, soma de 1 a 1 = 1
    assert f(1) == [1]


def test_c4_r1():
    # [R1/fronteira] n=2: índice 1 ímpar (soma=1), índice 2 par (fatorial=2)
    assert f(2) == [1, 2]


def test_c5_r1():
    # [R1/normal] n=3: índice 3 ímpar, soma 1+2+3=6
    assert f(3) == [1, 2, 6]


def test_c6_r1():
    # [R1/normal] n=4: índice 4 par, fatorial 24
    assert f(4) == [1, 2, 6, 24]


def test_c7_r1():
    # [R1/normal] n=6: último índice par, 6! = 720 e soma 1..5 = 15 nos ímpares
    assert f(6) == [1, 2, 6, 24, 15, 720]


def test_c8_r1():
    # [R1/normal] n=7: índice 7 ímpar, soma 1..7 = 28
    assert f(7) == [1, 2, 6, 24, 15, 720, 28]


def test_c9_r1():
    # [R1/normal] n=8: índice 8 par, 8! = 40320
    assert f(8) == [1, 2, 6, 24, 15, 720, 28, 40320]


def test_c10_r1():
    # [R1/normal] n=10: verifica índices pares 2,4,6,8,10 e ímpares 1,3,5,7,9
    assert f(10) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800]


def test_c11_r1():
    # [R1/normal] Elemento no índice 1 (ímpar) é a soma 1 e não o fatorial; comprovado com n=1 já coberto, reforça com n=9 (soma 1..9 = 45 no índice 9)
    assert f(9) == [1, 2, 6, 24, 15, 720, 28, 40320, 45]


def test_c12_r1():
    # [R1/normal] Fatorial de índice par 4 deve ser 24, não soma 1..4 = 10
    assert f(4) == [1, 2, 6, 24]


def test_c13_r1():
    # [R1/normal] Índice 5 ímpar: soma 1..5 = 15, não fatorial 120
    assert f(5) == [1, 2, 6, 24, 15]


def test_c14_r1():
    # [R1/normal] Índice 2 par: fatorial 2 (1*2), e não soma 1+2 = 3
    assert f(2) == [1, 2]


def test_c15_r1():
    # [R1/normal] Índice 3 ímpar: soma 6, e não fatorial 6 coincidente — caso com n=3 reforça tamanho 3
    assert f(3) == [1, 2, 6]


def test_c16_r1():
    # [R1/normal] n=12: índice 12 par, 12! = 479001600; ímpar 11 soma 66
    assert f(12) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600]


def test_c17_r1():
    # [R1/normal] n=11: índice 11 ímpar, soma 1..11 = 66
    assert f(11) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66]


def test_c18_r1():
    # [R1/normal] Tamanho da lista retornada é igual a n (n=7 gera 7 elementos)
    assert f(7) == [1, 2, 6, 24, 15, 720, 28]


def test_c19_r1():
    # [R1/invalida] n negativo não é tamanho válido de lista
    with pytest.raises(ValueError):
        f(-1)


def test_c20_r1():
    # [R1/invalida] n não inteiro (float) não define tamanho de lista
    with pytest.raises(TypeError):
        f(2.5)


def test_c21_r1():
    # [R1/invalida] n do tipo string não é inteiro
    with pytest.raises(TypeError):
        f('5')
