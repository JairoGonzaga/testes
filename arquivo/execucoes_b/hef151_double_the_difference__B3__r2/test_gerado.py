"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef151_double_the_difference."""

import math

import pytest

from alvo import double_the_difference


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma dos quadrados dos ímpares em [1,3,2,0]
    r = double_the_difference([1, 3, 2, 0])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: apenas negativos e zero, resultado 0
    r = double_the_difference([-1, -2, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: ímpar positivo com negativo par ignorado
    r = double_the_difference([9, -2])
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c4_r1():
    # [R1/normal] Lista contendo apenas zero
    r = double_the_difference([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Lista vazia deve retornar 0
    r = double_the_difference([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] Único ímpar positivo simples
    r = double_the_difference([5])
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c7_r1():
    # [R1/normal] Apenas pares positivos resultam em 0
    r = double_the_difference([2, 4, 6])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Vários ímpares positivos somados como quadrados
    r = double_the_difference([1, 3, 5])
    assert type(r).__name__ == 'int'
    assert r == 35


def test_c9_r1():
    # [R1/normal] Mistura de ímpares e pares positivos
    r = double_the_difference([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 35


def test_c10_r1():
    # [R1/normal] Ímpar negativo deve ser ignorado
    r = double_the_difference([-3, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c11_r1():
    # [R1/normal] Somente ímpares negativos resultam em 0
    r = double_the_difference([-1, -3, -5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Menor ímpar positivo 1 (limite inferior dos ímpares positivos)
    r = double_the_difference([1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Menor negativo ímpar -1 é ignorado (fronteira do negativo)
    r = double_the_difference([-1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Zero é par e não contribui (fronteira entre negativo, zero e positivo)
    r = double_the_difference([-1, 0, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Par 2 logo acima do zero não contribui
    r = double_the_difference([2, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Ímpar 3 logo acima do limite 1
    r = double_the_difference([3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c17_r1():
    # [R1/fronteira] Lista com um único elemento par positivo
    r = double_the_difference([2])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/fronteira] Lista com um único elemento negativo par
    r = double_the_difference([-2])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/invalida] Valores não inteiros (float) devem ser ignorados
    r = double_the_difference([1.5, 3.0, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c20_r1():
    # [R1/invalida] Valores não inteiros como string devem ser ignorados
    r = double_the_difference(['1', 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c21_r1():
    # [R1/invalida] Booleano não é inteiro considerado válido e deve ser ignorado
    r = double_the_difference([True, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c22_r1():
    # [R1/invalida] Valor None na lista deve ser ignorado
    r = double_the_difference([None, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c23_r1():
    # [R1/invalida] Float ímpar equivalente (3.0) não é inteiro e deve ser ignorado
    r = double_the_difference([3.0, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c24_r1():
    # [R1/normal] Ímpar de dois dígitos elevado ao quadrado
    r = double_the_difference([11])
    assert type(r).__name__ == 'int'
    assert r == 121
