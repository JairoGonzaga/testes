"""Testes gerados pela condição B2 (agente v2) para hef128_prod_signs."""

import math

import pytest

from alvo import prod_signs


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: magnitudes somadas multiplicadas pelo produto dos sinais, com sinal negativo resultando em -9
    assert prod_signs([1, 2, 2, -4]) == -9


def test_c2_r1():
    # [R1/normal] Zero no array zera o produto dos sinais, resultando em 0
    assert prod_signs([0, 1]) == 0


def test_c3_r1():
    # [R1/fronteira] Array vazio retorna None
    assert prod_signs([]) == None


def test_c4_r1():
    # [R1/normal] Único elemento positivo: soma das magnitudes (5) vezes sinal +1
    assert prod_signs([5]) == 5


def test_c5_r1():
    # [R1/normal] Único elemento negativo: magnitude 5 vezes sinal -1
    assert prod_signs([-5]) == -5


def test_c6_r1():
    # [R1/normal] Único elemento zero: magnitude 0 vezes sinal 0
    assert prod_signs([0]) == 0


def test_c7_r1():
    # [R1/normal] Dois negativos: produto dos sinais é +1, soma das magnitudes 3+4=7
    assert prod_signs([-3, -4]) == 7


def test_c8_r1():
    # [R1/normal] Um negativo entre positivos: produto dos sinais -1, soma das magnitudes 1+2+3=6
    assert prod_signs([1, -2, 3]) == -6


def test_c9_r1():
    # [R1/normal] Três negativos: produto dos sinais -1, soma das magnitudes 1+2+3=6
    assert prod_signs([-1, -2, -3]) == -6


def test_c10_r1():
    # [R1/normal] Quatro negativos: produto dos sinais +1, soma das magnitudes 1+2+3+4=10
    assert prod_signs([-1, -2, -3, -4]) == 10


def test_c11_r1():
    # [R1/normal] Todos positivos: soma das magnitudes com sinal +1
    assert prod_signs([1, 2, 3, 4]) == 10


def test_c12_r1():
    # [R1/normal] Zero no meio de elementos negativos anula o resultado, mesmo com sinais negativos
    assert prod_signs([-1, 0, -2]) == 0


def test_c13_r1():
    # [R1/normal] Vários zeros com positivos: produto dos sinais zero, resultado zero
    assert prod_signs([0, 0, 7, 9]) == 0


def test_c14_r1():
    # [R1/normal] Array só com zeros retorna 0
    assert prod_signs([0, 0, 0]) == 0


def test_c15_r1():
    # [R1/normal] Magnitudes grandes preservadas na soma, produto de sinais negativo
    assert prod_signs([-100, 200, -300]) == 600


def test_c16_r1():
    # [R1/normal] Elementos repetidos com sinais positivos: 2+2+2 com sinal +1
    assert prod_signs([2, 2, 2]) == 6


def test_c17_r1():
    # [R1/normal] Dois positivos e um negativo: sinal -1, soma das magnitudes 10+20+30=60
    assert prod_signs([10, 20, -30]) == -60


def test_c18_r1():
    # [R1/normal] Par de negativos com magnitudes diferentes: sinal +1, soma 1+99=100
    assert prod_signs([-1, -99]) == 100


def test_c19_r1():
    # [R1/fronteira] Menor magnitude não nula positiva, único elemento: resultado 1
    assert prod_signs([1]) == 1


def test_c20_r1():
    # [R1/fronteira] Menor magnitude não nula negativa, único elemento: resultado -1
    assert prod_signs([-1]) == -1


def test_c21_r1():
    # [R1/normal] Mistura de sinais com zero na última posição: produto zero
    assert prod_signs([3, -4, 0]) == 0


def test_c22_r1():
    # [R1/normal] Array com quatro elementos e três negativos: sinal -1, soma 1+2+3+4=10
    assert prod_signs([-1, -2, -3, 4]) == 10
