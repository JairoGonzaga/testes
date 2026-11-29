"""Testes gerados pela condição B (agente) para hef151_double_the_difference."""

import math

import pytest

from alvo import double_the_difference


def test_c1_r1():
    # [R1/normal] Soma dos quadrados dos ímpares positivos, ignorando pares e zero (exemplo da docstring)
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_c2_r1():
    # [R1/normal] Apenas negativos e zero resultam em 0 (exemplo da docstring)
    assert double_the_difference([-1, -2, 0]) == 0


def test_c3_r1():
    # [R1/normal] Ímpar positivo elevado ao quadrado e par negativo ignorado (exemplo da docstring)
    assert double_the_difference([9, -2]) == 81


def test_c4_r1():
    # [R1/normal] Zero isolado não contribui para a soma (exemplo da docstring)
    assert double_the_difference([0]) == 0


def test_c5_r1():
    # [R1/normal] Lista vazia retorna 0
    assert double_the_difference([]) == 0


def test_c6_r1():
    # [R1/normal] Lista somente com ímpares positivos soma seus quadrados
    assert double_the_difference([1, 3, 5]) == 35


def test_c7_r1():
    # [R1/fronteira] Menor ímpar positivo (1) gera quadrado 1
    assert double_the_difference([1]) == 1


def test_c8_r1():
    # [R1/fronteira] Menor ímpar negativo (-1) é ignorado
    assert double_the_difference([-1]) == 0


def test_c9_r1():
    # [R1/fronteira] Apenas um par positivo (2) não contribui
    assert double_the_difference([2]) == 0


def test_c10_r1():
    # [R1/normal] Ímpar positivo grande gera quadrado correto
    assert double_the_difference([99]) == 9801


def test_c11_r1():
    # [R1/fronteira] Número decimal não inteiro é ignorado mesmo sendo positivo e de valor ímpar aparente
    assert double_the_difference([1.5, 3]) == 9


def test_c12_r1():
    # [R1/invalida] Valor não inteiro (decimal) em posição ímpar aparente é ignorado, não gera erro
    assert double_the_difference([3.0]) == 0
