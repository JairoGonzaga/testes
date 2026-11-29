"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef151_double_the_difference."""

import math

import pytest

from alvo import double_the_difference


def test_c1_r1():
    # [R1/normal] Lista mista com ímpares, pares e zero: soma dos quadrados dos ímpares (exemplo da docstring)
    r = double_the_difference([1, 3, 2, 0])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c2_r1():
    # [R1/normal] Apenas negativos e zero: nenhum número é considerado, resultado 0 (exemplo da docstring)
    r = double_the_difference([-1, -2, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Ímpar positivo seguido de negativo par: só o ímpar positivo conta (exemplo da docstring)
    r = double_the_difference([9, -2])
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c4_r1():
    # [R1/normal] Único zero na lista: resultado 0 (exemplo da docstring)
    r = double_the_difference([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Lista vazia: deve retornar 0
    r = double_the_difference([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] Único ímpar positivo pequeno: quadrado do próprio valor
    r = double_the_difference([3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c7_r1():
    # [R1/normal] Apenas pares positivos: nenhum ímpar, resultado 0
    r = double_the_difference([2, 4, 6])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Vários ímpares positivos: soma de seus quadrados
    r = double_the_difference([1, 3, 5])
    assert type(r).__name__ == 'int'
    assert r == 35


def test_c9_r1():
    # [R1/normal] Ímpares negativos ignorados mesmo sendo ímpares
    r = double_the_difference([-3, 5])
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c10_r1():
    # [R1/normal] Lista com repetição de ímpares: cada ocorrência soma seu quadrado
    r = double_the_difference([1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c11_r1():
    # [R1/normal] Ordem dos elementos não altera o resultado
    r = double_the_difference([5, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 26


def test_c12_r1():
    # [R1/fronteira] Menor ímpar positivo, 1, no limite inferior dos positivos
    r = double_the_difference([1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Zero como limite entre negativos e positivos: não deve contar
    r = double_the_difference([0, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/fronteira] Negativo imediatamente abaixo do zero (-1) é ignorado
    r = double_the_difference([-1, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Par imediatamente acima de um ímpar (2 ao lado de 1): só o ímpar conta
    r = double_the_difference([2, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Ímpar 1 ao lado de 0 e de 2, limite de paridade
    r = double_the_difference([0, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/invalida] Número não inteiro (float) deve ser ignorado
    r = double_the_difference([1.5, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c18_r1():
    # [R1/invalida] Float com valor inteiro (3.0) não é inteiro: deve ser ignorado
    r = double_the_difference([3.0, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/invalida] Valores não numéricos (string) devem ser ignorados
    r = double_the_difference(['a', 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c20_r1():
    # [R1/invalida] Negativo não inteiro é ignorado por ser negativo e não inteiro
    r = double_the_difference([-1.5, 2])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/invalida] Booleano True não deve ser tratado como inteiro ímpar
    r = double_the_difference([True, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c22_r1():
    # [R1/normal] Mistura de válidos e inválidos: apenas ímpares não negativos inteiros somam
    r = double_the_difference([1, -3, 2.5, 4, 5, 'x'])
    assert type(r).__name__ == 'int'
    assert r == 26
