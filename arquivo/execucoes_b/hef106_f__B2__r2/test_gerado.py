"""Testes gerados pela condição B2 (agente v2) para hef106_f."""

import math

import pytest

from alvo import f


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: f(5) produz [1, 2, 6, 24, 15]
    assert f(5) == [1, 2, 6, 24, 15]


def test_c2_r1():
    # [R1/fronteira] n=0 produz lista vazia (tamanho n=0)
    assert f(0) == []


def test_c3_r1():
    # [R1/fronteira] n=1: índice 1 é ímpar, soma de 1 até 1 = 1
    assert f(1) == [1]


def test_c4_r1():
    # [R1/fronteira] n=2: índice 1 ímpar (soma=1), índice 2 par (fatorial=2)
    assert f(2) == [1, 2]


def test_c5_r1():
    # [R1/normal] n=3: índice 3 ímpar, soma 1+2+3=6
    assert f(3) == [1, 2, 6]


def test_c6_r1():
    # [R1/normal] n=4: índice 4 par, fatorial 4! = 24
    assert f(4) == [1, 2, 6, 24]


def test_c7_r1():
    # [R1/normal] n=6: índice 6 par, 6! = 720; índice 5 ímpar, soma 1..5 = 15
    assert f(6) == [1, 2, 6, 24, 15, 720]


def test_c8_r1():
    # [R1/normal] n=7: índice 7 ímpar, soma 1..7 = 28
    assert f(7) == [1, 2, 6, 24, 15, 720, 28]


def test_c9_r1():
    # [R1/normal] n=8: índice 8 par, 8! = 40320
    assert f(8) == [1, 2, 6, 24, 15, 720, 28, 40320]


def test_c10_r1():
    # [R1/normal] n=10: índice 10 par, 10! = 3628800; índice 9 ímpar, soma 1..9 = 45
    assert f(10) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800]


def test_c11_r1():
    # [R1/normal] Índice ímpar 1 com n grande: primeiro elemento é sempre 1
    assert f(12) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600]


def test_c12_r1():
    # [R1/normal] Segundo elemento (índice 2, par) é 2! = 2
    assert f(2) == [1, 2]


def test_c13_r1():
    # [R1/normal] Índice 5 (ímpar) usa soma 1+...+5 = 15, não fatorial 120
    assert f(5) == [1, 2, 6, 24, 15]


def test_c14_r1():
    # [R1/normal] Índice 9 (ímpar) usa soma 1+...+9 = 45
    assert f(9) == [1, 2, 6, 24, 15, 720, 28, 40320, 45]


def test_c15_r1():
    # [R1/normal] Índice 11 (ímpar) usa soma 1+...+11 = 66
    assert f(11) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66]


def test_c16_r1():
    # [R1/normal] Índice 12 (par) usa fatorial 12! = 479001600
    assert f(12) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600]


def test_c17_r1():
    # [R1/normal] Tamanho da lista retornada é exatamente n (n=7)
    assert f(7) == [1, 2, 6, 24, 15, 720, 28]


def test_c18_r1():
    # [R1/normal] Tipo de retorno é lista (n=3), com elementos inteiros
    assert f(3) == [1, 2, 6]


def test_c19_r1():
    # [R1/normal] Número grande de elementos: n=15, último índice ímpar 15 = soma 1..15 = 120
    assert f(15) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600, 91, 87178291200, 120]


def test_c20_r1():
    # [R1/normal] Índice 14 (par) usa fatorial 14! = 87178291200, valor exato
    assert f(14) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600, 91, 87178291200]


def test_c21_r1():
    # [R1/invalida] n negativo não é um tamanho de lista válido (regras não definem retorno; apenas verifica rejeição por erro de valor)
    with pytest.raises(ValueError):
        f(-1)


def test_c22_r1():
    # [R1/invalida] n não inteiro (float) não define tamanho de lista válido
    with pytest.raises(TypeError):
        f(2.5)
