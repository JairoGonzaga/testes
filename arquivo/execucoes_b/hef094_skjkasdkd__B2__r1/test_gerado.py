"""Testes gerados pela condição B2 (agente v2) para hef094_skjkasdkd."""

import math

import pytest

from alvo import skjkasdkd


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: maior primo é 181, soma dos dígitos 10
    assert skjkasdkd([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]) == 10


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: maior primo é 4597, soma dos dígitos 25
    assert skjkasdkd([1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]) == 25


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: maior primo é 5107, soma dos dígitos 13
    assert skjkasdkd([1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]) == 13


def test_c4_r1():
    # [R1/normal] Exemplo 4 da docstring: maior primo é 99? não — maior primo é 83, soma 11
    assert skjkasdkd([0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]) == 11


def test_c5_r1():
    # [R1/normal] Exemplo 5 da docstring: maior primo é 3, soma 3
    assert skjkasdkd([0, 81, 12, 3, 1, 21]) == 3


def test_c6_r1():
    # [R1/normal] Exemplo 6 da docstring: maior primo é 7, soma 7
    assert skjkasdkd([0, 8, 1, 2, 1, 7]) == 7


def test_c7_r1():
    # [R1/fronteira] Lista com um único elemento primo: retorna soma dos dígitos desse primo
    assert skjkasdkd([2]) == 2


def test_c8_r1():
    # [R1/fronteira] Primo de dois dígitos único: 97 -> 9+7=16
    assert skjkasdkd([97]) == 16


def test_c9_r1():
    # [R1/fronteira] Lista sem nenhum primo (apenas 0, 1, 4, 9): sem primo, nada a somar
    assert skjkasdkd([0, 1, 4, 9]) == 0


def test_c10_r1():
    # [R1/fronteira] Lista de valores negativos e zero, sem primos positivos
    assert skjkasdkd([-7, -3, 0, 1, -2]) == 0


def test_c11_r1():
    # [R1/fronteira] Maior primo aparece repetido: a soma dos dígitos do primo é a mesma
    assert skjkasdkd([11, 11, 5, 11]) == 2


def test_c12_r1():
    # [R1/fronteira] Primos ordenados de forma crescente: o maior está no fim
    assert skjkasdkd([2, 3, 5, 7, 11, 13]) == 4


def test_c13_r1():
    # [R1/fronteira] Primos ordenados de forma decrescente: o maior está no início
    assert skjkasdkd([13, 11, 7, 5, 3, 2]) == 4


def test_c14_r1():
    # [R1/normal] Maior primo com dígitos que somam um valor não trivial: 1009 é primo, 1+0+0+9=10
    assert skjkasdkd([1009, 500, 2]) == 10


def test_c15_r1():
    # [R1/normal] Primo grande com muitos dígitos: 7919 é primo, 7+9+1+9=26
    assert skjkasdkd([4, 6, 8, 7919, 7907]) == 26


def test_c16_r1():
    # [R1/fronteira] Lista com apenas o número 1 (não é primo): sem primo, retorna 0
    assert skjkasdkd([1]) == 0


def test_c17_r1():
    # [R1/fronteira] Lista com apenas o número 0: sem primo, retorna 0
    assert skjkasdkd([0]) == 0


def test_c18_r1():
    # [R1/fronteira] Lista com apenas o número 2 (menor primo e par): retorna 2
    assert skjkasdkd([2, 4, 6, 8]) == 2


def test_c19_r1():
    # [R1/normal] Primos grandes com mesma soma de dígitos: 101 e 11 -> maior é 101, soma 2
    assert skjkasdkd([11, 101, 13]) == 2


def test_c20_r1():
    # [R1/normal] Primo grande de quatro dígitos misturado a compostos: 9973 é primo, 9+9+7+3=28
    assert skjkasdkd([9999, 9973, 1000, 8000]) == 28


def test_c21_r1():
    # [R1/invalida] Entrada que não é uma lista (um inteiro isolado) não é aceita pelas regras
    with pytest.raises(TypeError):
        skjkasdkd(7)
