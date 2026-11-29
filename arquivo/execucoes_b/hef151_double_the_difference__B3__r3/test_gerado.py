"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef151_double_the_difference."""

import math

import pytest

from alvo import double_the_difference


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mistura de ímpares e pares positivos
    r = double_the_difference([1, 3, 2, 0])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c2_r1():
    # [R1/normal] Somente negativos e zero resultam em 0
    r = double_the_difference([-1, -2, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Ímpar positivo seguido de negativo par: só o primeiro conta
    r = double_the_difference([9, -2])
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c4_r1():
    # [R1/normal] Lista contendo apenas zero
    r = double_the_difference([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Lista vazia retorna 0
    r = double_the_difference([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] Único ímpar positivo elevado ao quadrado
    r = double_the_difference([5])
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c7_r1():
    # [R1/normal] Somente pares positivos resultam em 0
    r = double_the_difference([2, 4, 6])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Vários ímpares positivos somam os quadrados
    r = double_the_difference([1, 3, 5])
    assert type(r).__name__ == 'int'
    assert r == 35


def test_c9_r1():
    # [R1/normal] Ímpar negativo é ignorado, ímpar positivo conta
    r = double_the_difference([-3, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c10_r1():
    # [R1/fronteira] Valor 1 (menor ímpar positivo)
    r = double_the_difference([1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] Valor -1 (menor em módulo ímpar negativo, deve ser ignorado)
    r = double_the_difference([-1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Zero isolado é fronteira entre positivo e negativo
    r = double_the_difference([0, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Par positivo 2 (vizinho do ímpar 1) não contribui
    r = double_the_difference([2, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/fronteira] Ímpar 3 seguido de par 4: só 9 é somado
    r = double_the_difference([3, 4])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c15_r1():
    # [R1/fronteira] Negativo -2 (par negativo) seguido de ímpar 1
    r = double_the_difference([-2, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/normal] Lista com repetição de ímpares positivos
    r = double_the_difference([7, 7, 7])
    assert type(r).__name__ == 'int'
    assert r == 147


def test_c17_r1():
    # [R1/normal] Mistura de negativos ímpares e positivos ímpares
    r = double_the_difference([-5, 2, 3, -4, 1])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c18_r1():
    # [R1/invalida] Número não inteiro (float) deve ser ignorado
    r = double_the_difference([1.5, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c19_r1():
    # [R1/invalida] Float com valor inteiro (3.0) ainda não é inteiro e deve ser ignorado
    r = double_the_difference([3.0, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/invalida] Strings na lista não são inteiros e devem ser ignoradas
    r = double_the_difference(['3', 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/invalida] Booleano True não é inteiro considerado para soma
    r = double_the_difference([True, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c22_r1():
    # [R1/invalida] Lista somente com não inteiros retorna 0
    r = double_the_difference([1.5, 'a', 2.5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c23_r1():
    # [R1/normal] Ímpar grande positivo elevado ao quadrado
    r = double_the_difference([11, 2])
    assert type(r).__name__ == 'int'
    assert r == 121


def test_c24_r1():
    # [R1/normal] Somente ímpares negativos resultam em 0
    r = double_the_difference([-1, -3, -5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c25_r1():
    # [R1/fronteira] Lista de tamanho um com par positivo
    r = double_the_difference([2])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c26_r1():
    # [R1/normal] Ordem não afeta o resultado (ímpares em posições diferentes)
    r = double_the_difference([3, 0, 1])
    assert type(r).__name__ == 'int'
    assert r == 10
