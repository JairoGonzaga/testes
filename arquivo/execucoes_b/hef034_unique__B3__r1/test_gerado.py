"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef034_unique."""

import math

import pytest

from alvo import unique


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: elementos repetidos removidos e lista ordenada
    r = unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    assert type(r).__name__ == 'list'
    assert r == [0, 2, 3, 5, 9, 123]


def test_c2_r1():
    # [R1/normal] Lista já sem repetições e já ordenada deve permanecer igual
    r = unique([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Lista sem repetições em ordem decrescente deve ser ordenada em ordem crescente
    r = unique([3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c4_r1():
    # [R1/normal] Todos os elementos iguais devem resultar em um único elemento
    r = unique([7, 7, 7, 7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c5_r1():
    # [R1/normal] Números negativos e positivos misturados, com repetições
    r = unique([-1, 3, -1, 0, 3, -5])
    assert type(r).__name__ == 'list'
    assert r == [-5, -1, 0, 3]


def test_c6_r1():
    # [R1/normal] Repetições intercaladas em ordem não monotônica
    r = unique([4, 1, 4, 2, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4]


def test_c7_r1():
    # [R1/normal] Strings com repetições devem ser deduplicadas e ordenadas lexicograficamente
    r = unique(['b', 'a', 'b', 'c', 'a'])
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c']


def test_c8_r1():
    # [R1/normal] Floats com repetições devem ser deduplicados e ordenados
    r = unique([2.5, 1.0, 2.5, 0.5])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.5, 1.0, 2.5], rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Zero como valor repetido e presente junto de outros inteiros
    r = unique([0, 0, 1, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1]


def test_c10_r1():
    # [R1/normal] Valor grande repetido deve aparecer uma única vez no fim da lista ordenada
    r = unique([10, 1000, 10, 1000, 5])
    assert type(r).__name__ == 'list'
    assert r == [5, 10, 1000]


def test_c11_r1():
    # [R1/fronteira] Lista vazia: nenhum elemento a retornar
    r = unique([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Lista com um único elemento
    r = unique([42])
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c13_r1():
    # [R1/fronteira] Lista com exatamente dois elementos iguais (menor caso com repetição)
    r = unique([9, 9])
    assert type(r).__name__ == 'list'
    assert r == [9]


def test_c14_r1():
    # [R1/fronteira] Lista com exatamente dois elementos distintos em ordem inversa
    r = unique([8, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 8]


def test_c15_r1():
    # [R1/fronteira] Valores-limite de inteiros pequenos negativos e zero, sem repetição
    r = unique([-1, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [-1, 0, 1]


def test_c16_r1():
    # [R1/fronteira] Duas strings vazias e uma não vazia: string vazia também é elemento único
    r = unique(['', '', 'a'])
    assert type(r).__name__ == 'list'
    assert r == ['', 'a']


def test_c17_r1():
    # [R1/fronteira] Lista com um elemento repetido exatamente duas vezes entre elementos únicos
    r = unique([3, 1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c18_r1():
    # [R1/fronteira] Dois valores que diferem apenas em 1 não devem ser mesclados
    r = unique([5, 6, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [5, 6]
