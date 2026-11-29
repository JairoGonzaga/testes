"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef042_incr_list."""

import math

import pytest

from alvo import incr_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista pequena de inteiros positivos
    r = incr_list([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lista com repetições e valores variados
    r = incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123])
    assert type(r).__name__ == 'list'
    assert r == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_c3_r1():
    # [R1/normal] Lista com um único elemento positivo
    r = incr_list([7])
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c4_r1():
    # [R1/normal] Lista com dois elementos
    r = incr_list([10, 20])
    assert type(r).__name__ == 'list'
    assert r == [11, 21]


def test_c5_r1():
    # [R1/normal] Lista com todos os elementos iguais
    r = incr_list([4, 4, 4, 4])
    assert type(r).__name__ == 'list'
    assert r == [5, 5, 5, 5]


def test_c6_r1():
    # [R1/normal] Lista de inteiros negativos
    r = incr_list([-1, -5, -3])
    assert type(r).__name__ == 'list'
    assert r == [0, -4, -2]


def test_c7_r1():
    # [R1/normal] Lista mista de negativos, zero e positivos
    r = incr_list([-2, 0, 2])
    assert type(r).__name__ == 'list'
    assert r == [-1, 1, 3]


def test_c8_r1():
    # [R1/normal] Lista de inteiros em ordem decrescente
    r = incr_list([9, 6, 3, 0])
    assert type(r).__name__ == 'list'
    assert r == [10, 7, 4, 1]


def test_c9_r1():
    # [R1/normal] Lista com números de dois dígitos
    r = incr_list([11, 22, 33])
    assert type(r).__name__ == 'list'
    assert r == [12, 23, 34]


def test_c10_r1():
    # [R1/normal] Lista de floats simples
    r = incr_list([1.5, 2.0, 0.5])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([2.5, 3.0, 1.5], rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/fronteira] Lista vazia: nenhum elemento a incrementar, resultado vazio
    r = incr_list([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Zero como único elemento (limite inferior do intervalo não negativo)
    r = incr_list([0])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c13_r1():
    # [R1/fronteira] Fronteira entre negativo e não negativo: -1 e 0 juntos
    r = incr_list([-1, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1]


def test_c14_r1():
    # [R1/fronteira] Fronteira do zero com 1 (o zero vira 1 e o 1 vira 2)
    r = incr_list([0, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c15_r1():
    # [R1/fronteira] Valores grandes próximos de uma potência de 10 (99 e 100)
    r = incr_list([99, 100])
    assert type(r).__name__ == 'list'
    assert r == [100, 101]


def test_c16_r1():
    # [R1/fronteira] Lista de tamanho médio com elementos repetidos em posições diferentes
    r = incr_list([1, 2, 1, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 2, 3, 2]


def test_c17_r1():
    # [R1/fronteira] Floats muito pequenos perto de zero
    r = incr_list([0.0, 0.001])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([1.0, 1.001], rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/normal] Lista com valores crescentes sequenciais
    r = incr_list([1, 2, 3, 4, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 4, 5, 6, 7]
