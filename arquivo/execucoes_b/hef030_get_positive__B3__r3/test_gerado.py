"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef030_get_positive."""

import math

import pytest

from alvo import get_positive


def test_c1_r1():
    # [R1/normal] Lista mista com negativos, positivos e zero, exemplo da docstring
    r = get_positive([-1, 2, -4, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [2, 5, 6]


def test_c2_r1():
    # [R1/normal] Lista mista com zero e repetições, exemplo da docstring
    r = get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    assert type(r).__name__ == 'list'
    assert r == [5, 3, 2, 3, 9, 123, 1]


def test_c3_r1():
    # [R1/normal] Lista apenas com positivos deve ser retornada inteira
    r = get_positive([1, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4]


def test_c4_r1():
    # [R1/normal] Lista apenas com negativos deve resultar em lista vazia
    r = get_positive([-1, -2, -3])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/fronteira] Lista vazia de entrada
    r = get_positive([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/fronteira] Lista com um único elemento positivo
    r = get_positive([7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c7_r1():
    # [R1/fronteira] Lista com um único elemento negativo
    r = get_positive([-7])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c8_r1():
    # [R1/fronteira] Lista com um único zero (zero não é positivo)
    r = get_positive([0])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c9_r1():
    # [R1/fronteira] Zero entre positivos deve ser excluído
    r = get_positive([1, 0, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c10_r1():
    # [R1/fronteira] Apenas zeros devem resultar em lista vazia
    r = get_positive([0, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/fronteira] Valor 1, menor inteiro positivo, deve ser mantido
    r = get_positive([1, -1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c12_r1():
    # [R1/fronteira] Valor -1, menor inteiro negativo ao lado do zero, deve ser excluído
    r = get_positive([-1, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c13_r1():
    # [R1/normal] Preservação da ordem original dos positivos
    r = get_positive([3, -1, 1, -2, 2])
    assert type(r).__name__ == 'list'
    assert r == [3, 1, 2]


def test_c14_r1():
    # [R1/normal] Valores positivos repetidos devem ser mantidos
    r = get_positive([2, 2, -2, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2]


def test_c15_r1():
    # [R1/normal] Floats positivos devem ser mantidos e floats negativos excluídos
    r = get_positive([0.5, -0.5, 1.5, -1.5])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.5, 1.5], rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Float muito pequeno positivo (0.001) deve ser mantido
    r = get_positive([0.001, -0.001, 0.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.001], rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/normal] Lista com números de dois dígitos e negativos misturados
    r = get_positive([10, -20, 30, -40, 50])
    assert type(r).__name__ == 'list'
    assert r == [10, 30, 50]


def test_c18_r1():
    # [R1/normal] Lista alternando sinais positivo e negativo
    r = get_positive([1, -1, 2, -2, 3, -3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c19_r1():
    # [R1/normal] Positivo no início e no fim da lista, negativos no meio
    r = get_positive([4, -5, -6, 7])
    assert type(r).__name__ == 'list'
    assert r == [4, 7]


def test_c20_r1():
    # [R1/normal] Lista com apenas um negativo e um positivo
    r = get_positive([-9, 9])
    assert type(r).__name__ == 'list'
    assert r == [9]


def test_c21_r1():
    # [R1/fronteira] Lista com zeros e positivos apenas, zeros devem sair
    r = get_positive([0, 5, 0, 6])
    assert type(r).__name__ == 'list'
    assert r == [5, 6]


def test_c22_r1():
    # [R1/normal] Lista de tamanho médio com mistura de sinais
    r = get_positive([-3, 8, -1, 4, 0, -7, 2, 6])
    assert type(r).__name__ == 'list'
    assert r == [8, 4, 2, 6]
