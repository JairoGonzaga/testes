"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef145_order_by_points."""

import math

import pytest

from alvo import order_by_points


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com negativos e somas de dígitos repetidas, verifica a ordenação principal e o desempate pelo índice
    r = order_by_points([1, 11, -1, -11, -12])
    assert type(r).__name__ == 'list'
    assert r == [1, -1, 11, -11, -12]


def test_c2_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    r = order_by_points([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento
    r = order_by_points([5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c4_r1():
    # [R1/normal] Números de um só dígito positivos em ordem decrescente de valor
    r = order_by_points([9, 3, 7, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 7, 9]


def test_c5_r1():
    # [R1/normal] Números de um só dígito negativos, a soma usa o valor absoluto dos dígitos
    r = order_by_points([-9, -3, -7, -1])
    assert type(r).__name__ == 'list'
    assert r == [-1, -3, -7, -9]


def test_c6_r1():
    # [R1/normal] Ordenação por soma de dígitos com números de dois dígitos sem negativos
    r = order_by_points([10, 2, 11, 20])
    assert type(r).__name__ == 'list'
    assert r == [10, 2, 11, 20]


def test_c7_r1():
    # [R1/normal] Mistura de positivos e negativos com somas diferentes
    r = order_by_points([-20, 5, -3, 12])
    assert type(r).__name__ == 'list'
    assert r == [-20, -3, 12, 5]


def test_c8_r1():
    # [R1/normal] Todos os elementos com a mesma soma de dígitos, deve preservar a ordem original
    r = order_by_points([12, 21, 3, 30])
    assert type(r).__name__ == 'list'
    assert r == [12, 21, 3, 30]


def test_c9_r1():
    # [R1/normal] Elementos repetidos com a mesma soma, verifica estabilidade pelo índice
    r = order_by_points([4, 4, 2, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 4, 4]


def test_c10_r1():
    # [R1/fronteira] Zero como elemento, soma de dígitos zero é a menor possível
    r = order_by_points([3, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 3]


def test_c11_r1():
    # [R1/fronteira] Zero e negativo com soma igual, verifica desempate por índice
    r = order_by_points([0, -10, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, -10, 1]


def test_c12_r1():
    # [R1/fronteira] Dois elementos com soma igual em ordem invertida ao valor
    r = order_by_points([30, 3])
    assert type(r).__name__ == 'list'
    assert r == [30, 3]


def test_c13_r1():
    # [R1/normal] Número com muitos dígitos cuja soma é pequena comparado a um número curto de soma maior
    r = order_by_points([100, 19, 9])
    assert type(r).__name__ == 'list'
    assert r == [100, 9, 19]


def test_c14_r1():
    # [R1/normal] Todos negativos com somas variadas
    r = order_by_points([-99, -1, -10])
    assert type(r).__name__ == 'list'
    assert r == [-1, -10, -99]


def test_c15_r1():
    # [R1/normal] Lista com apenas um negativo e positivos de mesma soma absoluta
    r = order_by_points([-2, 2, -11])
    assert type(r).__name__ == 'list'
    assert r == [-2, 2, -11]


def test_c16_r1():
    # [R1/fronteira] Lista com dois elementos já ordenados pela soma
    r = order_by_points([1, 10])
    assert type(r).__name__ == 'list'
    assert r == [1, 10]


def test_c17_r1():
    # [R1/fronteira] Lista com dois elementos fora de ordem pela soma
    r = order_by_points([10, 1])
    assert type(r).__name__ == 'list'
    assert r == [10, 1]


def test_c18_r1():
    # [R1/normal] Sequência com somas crescentes e decrescentes intercaladas
    r = order_by_points([15, 2, 8, 6, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 15, 6, 8]


def test_c19_r1():
    # [R1/normal] Números de três dígitos com somas distintas
    r = order_by_points([999, 111, 500])
    assert type(r).__name__ == 'list'
    assert r == [111, 500, 999]


def test_c20_r1():
    # [R1/normal] Lista com grande quantidade de elementos pequenos para verificar a ordenação global
    r = order_by_points([7, 3, 12, 5, 21, 0, -4, 9])
    assert type(r).__name__ == 'list'
    assert r == [0, 3, 12, 21, -4, 5, 7, 9]


def test_c21_r1():
    # [R1/normal] Lista com duplicatas de somas diferentes entre elementos negativos e positivos
    r = order_by_points([-12, 21, -3, 3])
    assert type(r).__name__ == 'list'
    assert r == [-12, 21, -3, 3]
