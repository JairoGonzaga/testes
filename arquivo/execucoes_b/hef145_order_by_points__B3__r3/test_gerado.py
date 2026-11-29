"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef145_order_by_points."""

import math

import pytest

from alvo import order_by_points


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordenação por soma dos dígitos com lista mista de sinais
    r = order_by_points([1, 11, -1, -11, -12])
    assert type(r).__name__ == 'list'
    assert r == [1, -1, 11, -11, -12]


def test_c2_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia
    r = order_by_points([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento
    r = order_by_points([5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c4_r1():
    # [R1/normal] Lista já ordenada pela soma dos dígitos, sem empates
    r = order_by_points([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c5_r1():
    # [R1/normal] Lista em ordem inversa à soma dos dígitos, sem empates
    r = order_by_points([3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c6_r1():
    # [R1/normal] Empate total de soma: deve manter a ordem original (estabilidade)
    r = order_by_points([12, 21, 30, 3])
    assert type(r).__name__ == 'list'
    assert r == [12, 21, 30, 3]


def test_c7_r1():
    # [R1/normal] Empate entre número positivo e negativo de mesma soma de dígitos preserva índice original
    r = order_by_points([-3, 3])
    assert type(r).__name__ == 'list'
    assert r == [-3, 3]


def test_c8_r1():
    # [R1/normal] Empate entre negativo e positivo com ordem invertida na entrada
    r = order_by_points([3, -3])
    assert type(r).__name__ == 'list'
    assert r == [3, -3]


def test_c9_r1():
    # [R1/fronteira] Zero tem soma de dígitos 0, deve vir primeiro
    r = order_by_points([7, 0, 3])
    assert type(r).__name__ == 'list'
    assert r == [0, 3, 7]


def test_c10_r1():
    # [R1/fronteira] Lista contendo apenas zeros mantém a ordem original
    r = order_by_points([0, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0]


def test_c11_r1():
    # [R1/normal] Números negativos ordenados pela soma dos dígitos do valor absoluto
    r = order_by_points([-10, -2, -1])
    assert type(r).__name__ == 'list'
    assert r == [-10, -1, -2]


def test_c12_r1():
    # [R1/normal] Número de dois dígitos cuja soma (19) é maior que de um dígito, posicionado após
    r = order_by_points([19, 9])
    assert type(r).__name__ == 'list'
    assert r == [9, 19]


def test_c13_r1():
    # [R1/normal] Comparação entre dígitos de ordem de grandeza diferente (99 vs 100)
    r = order_by_points([100, 99])
    assert type(r).__name__ == 'list'
    assert r == [100, 99]


def test_c14_r1():
    # [R1/normal] Valores repetidos com somas iguais e diferentes misturados
    r = order_by_points([5, 5, 14, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 5, 5, 14]


def test_c15_r1():
    # [R1/normal] Lista com duplicatas idênticas, deve manter a ordem entre elas
    r = order_by_points([4, 4, 4])
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 4]


def test_c16_r1():
    # [R1/normal] Números grandes com somas de dígitos próximas
    r = order_by_points([1000, 111, 22])
    assert type(r).__name__ == 'list'
    assert r == [1000, 111, 22]


def test_c17_r1():
    # [R1/normal] Mistura de positivos e negativos com somas variadas
    r = order_by_points([-9, 8, -7, 6])
    assert type(r).__name__ == 'list'
    assert r == [6, -7, 8, -9]


def test_c18_r1():
    # [R1/fronteira] Dois elementos com somas iguais e ordem original não ordenada por valor
    r = order_by_points([21, 12])
    assert type(r).__name__ == 'list'
    assert r == [21, 12]


def test_c19_r1():
    # [R1/normal] Lista de tamanho moderado com somas aleatórias e alguns empates
    r = order_by_points([15, 6, 24, 33, -6, 42])
    assert type(r).__name__ == 'list'
    assert r == [15, 6, 24, 33, -6, 42]


def test_c20_r1():
    # [R1/normal] Números de um dígito negativos e positivos de mesma magnitude
    r = order_by_points([2, -2, 1, -1])
    assert type(r).__name__ == 'list'
    assert r == [1, -1, 2, -2]


def test_c21_r1():
    # [R1/fronteira] Valor 10 (soma 1) versus 1 (soma 1): empate, mantém ordem original
    r = order_by_points([10, 1])
    assert type(r).__name__ == 'list'
    assert r == [10, 1]
