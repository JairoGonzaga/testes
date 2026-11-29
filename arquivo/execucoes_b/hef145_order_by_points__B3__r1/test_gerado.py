"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef145_order_by_points."""

import math

import pytest

from alvo import order_by_points


def test_c1_r1():
    # [R1/normal] Exemplo principal da docstring com negativos e somas de dígitos iguais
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
    r = order_by_points([7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c4_r1():
    # [R1/normal] Lista já ordenada pela soma dos dígitos, sem empates
    r = order_by_points([1, 2, 3, 10])
    assert type(r).__name__ == 'list'
    assert r == [1, 10, 2, 3]


def test_c5_r1():
    # [R1/normal] Lista em ordem decrescente de soma dos dígitos
    r = order_by_points([9, 8, 7, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 7, 8, 9]


def test_c6_r1():
    # [R1/fronteira] Empate de soma dos dígitos entre elementos positivos: desempate pela ordem original
    r = order_by_points([12, 21, 3])
    assert type(r).__name__ == 'list'
    assert r == [12, 21, 3]


def test_c7_r1():
    # [R1/fronteira] Empate de soma: ordem original invertida (12 antes de 21) deve ser mantida
    r = order_by_points([21, 12])
    assert type(r).__name__ == 'list'
    assert r == [21, 12]


def test_c8_r1():
    # [R1/fronteira] Zero como valor isolado
    r = order_by_points([0, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 1]


def test_c9_r1():
    # [R1/fronteira] Zero e número com soma de dígitos zero em conjunto
    r = order_by_points([10, 0, 100])
    assert type(r).__name__ == 'list'
    assert r == [0, 10, 100]


def test_c10_r1():
    # [R1/normal] Somente números negativos com somas distintas
    r = order_by_points([-5, -3, -10])
    assert type(r).__name__ == 'list'
    assert r == [-10, -3, -5]


def test_c11_r1():
    # [R1/fronteira] Negativo e positivo com mesma soma de dígitos: desempate pela posição original
    r = order_by_points([-3, 3])
    assert type(r).__name__ == 'list'
    assert r == [-3, 3]


def test_c12_r1():
    # [R1/fronteira] Positivo antes do negativo com mesma soma: posição original preservada
    r = order_by_points([3, -3])
    assert type(r).__name__ == 'list'
    assert r == [3, -3]


def test_c13_r1():
    # [R1/normal] Números de um dígito com valores repetidos
    r = order_by_points([2, 2, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 2, 2]


def test_c14_r1():
    # [R1/fronteira] Elementos repetidos idênticos mantêm sua ordem relativa
    r = order_by_points([5, 5, 5])
    assert type(r).__name__ == 'list'
    assert r == [5, 5, 5]


def test_c15_r1():
    # [R1/normal] Mistura de números com dois, três e um dígito
    r = order_by_points([100, 10, 1, 99])
    assert type(r).__name__ == 'list'
    assert r == [100, 10, 1, 99]


def test_c16_r1():
    # [R1/fronteira] Números com somas de dígitos 9 e 10, limite entre valores próximos
    r = order_by_points([10, 9, 19, 18])
    assert type(r).__name__ == 'list'
    assert r == [10, 9, 18, 19]


def test_c17_r1():
    # [R1/normal] Negativos com dígitos de somas diferentes e ordem original embaralhada
    r = order_by_points([-12, -1, -11, 1])
    assert type(r).__name__ == 'list'
    assert r == [-1, 1, -11, -12]


def test_c18_r1():
    # [R1/fronteira] Vários empates em grupos diferentes, cada grupo ordenado pela posição original
    r = order_by_points([11, 2, 20, 3, 101])
    assert type(r).__name__ == 'list'
    assert r == [11, 2, 20, 101, 3]


def test_c19_r1():
    # [R1/normal] Duas listas distintas com a mesma soma de dígitos reordenadas pela posição
    r = order_by_points([30, 3, 21, 12])
    assert type(r).__name__ == 'list'
    assert r == [30, 3, 21, 12]


def test_c23_r1():
    # [R1/normal] Lista grande de inteiros pequenos com várias somas iguais
    r = order_by_points([10, 1, 100, 2, 11, 20, 3])
    assert type(r).__name__ == 'list'
    assert r == [10, 1, 100, 2, 11, 20, 3]


def test_c24_r1():
    # [R1/fronteira] Par de números com soma igual e sinais opostos em posições invertidas
    r = order_by_points([-21, 12])
    assert type(r).__name__ == 'list'
    assert r == [-21, 12]


def test_c25_r1():
    # [R1/normal] Lista com negativo de dois dígitos e positivo de um dígito cuja soma é menor
    r = order_by_points([-99, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, -99]
