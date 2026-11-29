"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef034_unique."""

import math

import pytest

from alvo import unique


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com duplicatas e fora de ordem
    r = unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    assert type(r).__name__ == 'list'
    assert r == [0, 2, 3, 5, 9, 123]


def test_c2_r1():
    # [R1/normal] Lista já ordenada e sem duplicatas
    r = unique([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Lista em ordem decrescente sem duplicatas
    r = unique([3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c4_r1():
    # [R1/normal] Todos os elementos iguais deve resultar em um único elemento
    r = unique([7, 7, 7, 7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c5_r1():
    # [R1/normal] Inteiros negativos e positivos misturados com duplicatas
    r = unique([-1, 4, -1, 0, 4, -3])
    assert type(r).__name__ == 'list'
    assert r == [-3, -1, 0, 4]


def test_c6_r1():
    # [R1/normal] Strings com duplicatas devem ser ordenadas lexicograficamente
    r = unique(['b', 'a', 'c', 'a'])
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c']


def test_c7_r1():
    # [R1/normal] Floats com duplicatas
    r = unique([2.5, 1.0, 2.5, 0.5])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.5, 1.0, 2.5], rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Zero como único elemento
    r = unique([0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c9_r1():
    # [R1/normal] Duplicatas de zero e de valores negativos próximos
    r = unique([0, 0, -1, -1, 0])
    assert type(r).__name__ == 'list'
    assert r == [-1, 0]


def test_c10_r1():
    # [R1/normal] Lista com um único elemento negativo
    r = unique([-5])
    assert type(r).__name__ == 'list'
    assert r == [-5]


def test_c11_r1():
    # [R1/normal] Valores grandes e pequenos misturados
    r = unique([1000, 1, 1000, 10])
    assert type(r).__name__ == 'list'
    assert r == [1, 10, 1000]


def test_c12_r1():
    # [R1/normal] Duas ocorrências de cada elemento distinto
    r = unique([2, 1, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c13_r1():
    # [R1/normal] Strings de um caractere com repetições
    r = unique(['z', 'y', 'z', 'x'])
    assert type(r).__name__ == 'list'
    assert r == ['x', 'y', 'z']


def test_c14_r1():
    # [R1/fronteira] Lista vazia deve resultar em lista vazia (limite inferior de tamanho)
    r = unique([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] Lista de dois elementos iguais (menor caso com duplicata)
    r = unique([4, 4])
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c16_r1():
    # [R1/fronteira] Lista de dois elementos distintos em ordem inversa
    r = unique([9, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 9]


def test_c17_r1():
    # [R1/fronteira] Valor logo abaixo de zero e logo acima de zero
    r = unique([1, -1, 0])
    assert type(r).__name__ == 'list'
    assert r == [-1, 0, 1]


def test_c18_r1():
    # [R1/fronteira] Lista com muitas repetições do mesmo elemento e um distinto
    r = unique([3, 3, 3, 3, 3, 3, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c19_r1():
    # [R1/fronteira] Strings vazia e não vazia com duplicata
    r = unique(['', 'a', '', 'a'])
    assert type(r).__name__ == 'list'
    assert r == ['', 'a']


def test_c20_r1():
    # [R1/fronteira] Lista com 10 elementos todos distintos e fora de ordem
    r = unique([9, 0, 8, 1, 7, 2, 6, 3, 5, 4])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
