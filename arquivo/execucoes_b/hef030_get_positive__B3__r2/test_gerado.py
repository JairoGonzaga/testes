"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef030_get_positive."""

import math

import pytest

from alvo import get_positive


def test_c1_r1():
    # [R1/normal] Lista mista com negativos e positivos, exemplo da docstring
    r = get_positive([-1, 2, -4, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [2, 5, 6]


def test_c2_r1():
    # [R1/normal] Lista com zeros, negativos e positivos repetidos, exemplo da docstring
    r = get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    assert type(r).__name__ == 'list'
    assert r == [5, 3, 2, 3, 9, 123, 1]


def test_c3_r1():
    # [R1/normal] Lista somente com positivos: deve retornar todos
    r = get_positive([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c4_r1():
    # [R1/normal] Lista somente com negativos: deve retornar vazia
    r = get_positive([-1, -2, -3])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/fronteira] Lista vazia: nenhum elemento positivo
    r = get_positive([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/fronteira] Lista com apenas zero: zero não é positivo
    r = get_positive([0])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/fronteira] Valor 1, menor inteiro positivo, deve ser incluído
    r = get_positive([1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c8_r1():
    # [R1/fronteira] Valor -1, menor inteiro negativo próximo do zero, deve ser excluído
    r = get_positive([-1])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c9_r1():
    # [R1/fronteira] Zero cercado por positivo e negativo: só o positivo permanece
    r = get_positive([-2, 0, 2])
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c10_r1():
    # [R1/fronteira] Positivos decimais muito pequenos devem ser incluídos
    r = get_positive([0.001, -0.001])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.001], rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] Floats positivos e negativos misturados
    r = get_positive([1.5, -2.5, 3.0, -4.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([1.5, 3.0], rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] Preservação da ordem original dos positivos
    r = get_positive([3, -1, 2, -5, 1])
    assert type(r).__name__ == 'list'
    assert r == [3, 2, 1]


def test_c13_r1():
    # [R1/normal] Duplicatas positivas devem ser mantidas
    r = get_positive([4, 4, -4, 4])
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 4]


def test_c14_r1():
    # [R1/normal] Lista com um único elemento positivo
    r = get_positive([7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c15_r1():
    # [R1/normal] Lista com um único elemento negativo
    r = get_positive([-7])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c16_r1():
    # [R1/normal] Lista somente com zeros
    r = get_positive([0, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c17_r1():
    # [R1/fronteira] Positivo no início e no fim da lista
    r = get_positive([1, -1, -2, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c18_r1():
    # [R1/normal] Números positivos de magnitude maior
    r = get_positive([100, -100, 50])
    assert type(r).__name__ == 'list'
    assert r == [100, 50]


def test_c19_r1():
    # [R1/normal] Lista de tamanho moderado com alternância de sinais
    r = get_positive([1, -2, 3, -4, 5, -6, 7, -8])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 5, 7]
