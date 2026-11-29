"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef035_max_element."""

import math

import pytest

from alvo import max_element


def test_c1_r1():
    # [R1/normal] Lista de inteiros positivos simples; máximo está no final
    r = max_element([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c2_r1():
    # [R1/normal] Máximo está no meio da lista
    r = max_element([1, 9, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c3_r1():
    # [R1/normal] Máximo está no início da lista
    r = max_element([7, 2, 5])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c4_r1():
    # [R1/normal] Lista com inteiros negativos e positivos misturados
    r = max_element([5, -3, 2, -8, 4])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c5_r1():
    # [R1/normal] Lista somente com números negativos; máximo é o menos negativo
    r = max_element([-5, -1, -10])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c6_r1():
    # [R1/normal] Lista com zero como maior elemento entre negativos
    r = max_element([-4, 0, -2])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/normal] Elementos repetidos do máximo
    r = max_element([3, 8, 8, 1])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c8_r1():
    # [R1/normal] Lista ordenada crescente
    r = max_element([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c9_r1():
    # [R1/normal] Lista ordenada decrescente
    r = max_element([9, 7, 4, 2])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c10_r1():
    # [R1/normal] Exemplo da docstring com valores mistos e máximo 123
    r = max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    assert type(r).__name__ == 'int'
    assert r == 123


def test_c11_r1():
    # [R1/normal] Números decimais (float) na lista
    r = max_element([1.5, 0.2, 3.75, 2.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(3.75, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] Mistura de inteiros e floats
    r = max_element([2, 2.5, 1, 2.25])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.5, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Lista com apenas um elemento: o próprio elemento é o máximo
    r = max_element([42])
    assert type(r).__name__ == 'int'
    assert r == 42


def test_c14_r1():
    # [R1/fronteira] Lista com dois elementos, maior no segundo
    r = max_element([1, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c15_r1():
    # [R1/fronteira] Lista com dois elementos, maior no primeiro
    r = max_element([10, -10])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c16_r1():
    # [R1/fronteira] Lista com um único elemento negativo
    r = max_element([-7])
    assert type(r).__name__ == 'int'
    assert r == -7


def test_c17_r1():
    # [R1/fronteira] Lista com um único elemento zero
    r = max_element([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/fronteira] Todos os elementos iguais
    r = max_element([4, 4, 4])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c19_r1():
    # [R1/fronteira] Diferença mínima entre o maior e o segundo maior (valores muito próximos)
    r = max_element([1.0, 1.0001])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0001, rel=1e-06, abs=1e-06)
