"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef135_can_arrange."""

import math

import pytest

from alvo import can_arrange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: último elemento fora de ordem no meio, retorna índice 3
    r = can_arrange([1, 2, 4, 3, 5])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c2_r1():
    # [R1/normal] Lista estritamente crescente, nenhum elemento viola a ordem, retorna -1
    r = can_arrange([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c3_r1():
    # [R1/normal] Lista com uma única violação no início
    r = can_arrange([2, 1, 3, 4])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/normal] Lista decrescente: todo elemento viola a ordem; deve retornar o maior índice possível (último)
    r = can_arrange([5, 4, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c5_r1():
    # [R1/normal] Múltiplas violações; deve retornar o maior índice entre elas
    r = can_arrange([1, 3, 2, 5, 4, 6])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c6_r1():
    # [R1/normal] Violação apenas no último par de elementos
    r = can_arrange([1, 2, 3, 5, 4])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/normal] Valores negativos com violação no meio
    r = can_arrange([-3, -1, -2, 0])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c8_r1():
    # [R1/normal] Valores negativos em ordem crescente, sem violação
    r = can_arrange([-5, -4, -3, -2])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c9_r1():
    # [R1/normal] Números decimais com violação
    r = can_arrange([1.5, 2.5, 2.0, 3.0])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/normal] Violação no início e no fim; deve retornar o índice da última violação
    r = can_arrange([3, 1, 2, 4, 0])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c11_r1():
    # [R1/fronteira] Lista com apenas um elemento: não há elemento precedente, retorna -1
    r = can_arrange([7])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c12_r1():
    # [R1/fronteira] Lista com dois elementos em ordem crescente: retorna -1
    r = can_arrange([1, 2])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c13_r1():
    # [R1/fronteira] Lista com dois elementos em ordem decrescente: violação no índice 1
    r = can_arrange([2, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/fronteira] Violação logo após o primeiro par válido (índice 2 é o primeiro a violar)
    r = can_arrange([1, 2, 1, 4])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c15_r1():
    # [R1/fronteira] Violação exatamente no último índice da lista
    r = can_arrange([1, 2, 3, 4, 0])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c16_r1():
    # [R1/fronteira] Diferença mínima: elementos consecutivos inteiros, violação ao descer 1 unidade
    r = can_arrange([10, 11, 12, 11])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c17_r1():
    # [R1/fronteira] Lista vazia: nenhum elemento existe para violar a ordem, retorna -1
    r = can_arrange([])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c18_r1():
    # [R1/fronteira] Lista com zero no meio e violação logo depois
    r = can_arrange([0, 1, -1, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c21_r1():
    # [R1/normal] Tupla como sequência de entrada, com violação no meio
    r = can_arrange((1, 3, 2, 4))
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c22_r1():
    # [R1/normal] Lista longa crescente com única violação no meio
    r = can_arrange([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 8, 11, 12])
    assert type(r).__name__ == 'int'
    assert r == 10
