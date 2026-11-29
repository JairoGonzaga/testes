"""Testes gerados pela condição B (agente) para hef151_double_the_difference."""

import math

import pytest

from alvo import double_the_difference


def test_c1_r1():
    # [R1/normal] Soma dos quadrados dos ímpares, ignorando pares (0 e 2) no exemplo da docstring
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_c2_r1():
    # [R1/normal] Lista apenas com negativos e zero resulta em 0
    assert double_the_difference([-1, -2, 0]) == 0


def test_c3_r1():
    # [R1/normal] Ímpar positivo elevado ao quadrado e negativo ignorado
    assert double_the_difference([9, -2]) == 81


def test_c4_r1():
    # [R1/fronteira] Única entrada zero resulta em 0
    assert double_the_difference([0]) == 0


def test_c5_r1():
    # [R1/fronteira] Lista vazia deve retornar 0
    assert double_the_difference([]) == 0


def test_c6_r1():
    # [R1/fronteira] Único ímpar positivo 1 retorna 1 (menor ímpar positivo)
    assert double_the_difference([1]) == 1


def test_c7_r1():
    # [R1/fronteira] Ímpar negativo -1 é ignorado, retorno 0
    assert double_the_difference([-1]) == 0


def test_c8_r1():
    # [R1/normal] Somente pares positivos não contribuem, retorno 0
    assert double_the_difference([2, 4, 6]) == 0


def test_c9_r1():
    # [R1/normal] Todos ímpares positivos: soma dos quadrados 1+9+25=35
    assert double_the_difference([1, 3, 5]) == 35


def test_c10_r1():
    # [R1/normal] Ímpares repetidos são somados cada ocorrência: 1+1=2
    assert double_the_difference([1, 1]) == 2


def test_c11_r1():
    # [R1/normal] Números não inteiros (float) são ignorados mesmo se ímpares em valor
    assert double_the_difference([1.5, 3.0, 5]) == 25


def test_c12_r1():
    # [R1/normal] Valor float que representa ímpar inteiro (3.0) não é inteiro e é ignorado
    assert double_the_difference([3.0]) == 0
