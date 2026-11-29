"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef135_can_arrange."""

import math

import pytest

from alvo import can_arrange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: o último elemento quebra a ordem crescente no índice 3
    r = can_arrange([1, 2, 4, 3, 5])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: array já ordenado crescente retorna -1
    r = can_arrange([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c3_r1():
    # [R1/normal] Quebra de ordem no primeiro par (índice 1) com demais elementos crescentes
    r = can_arrange([2, 1, 3, 4])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/normal] Quebra de ordem no último índice possível, único descréscimo no fim
    r = can_arrange([1, 2, 3, 5, 4])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c5_r1():
    # [R1/normal] Múltiplas quebras de ordem: deve retornar o maior índice
    r = can_arrange([5, 1, 4, 2, 6])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c6_r1():
    # [R1/normal] Array em ordem decrescente: todos os elementos a partir do índice 1 quebram a ordem, deve retornar o último índice
    r = can_arrange([5, 4, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/normal] Par de dois elementos em ordem crescente retorna -1
    r = can_arrange([1, 2])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c8_r1():
    # [R1/normal] Par de dois elementos em ordem decrescente retorna índice 1
    r = can_arrange([2, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/normal] Números negativos em ordem crescente retorna -1
    r = can_arrange([-3, -2, -1, 0])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c10_r1():
    # [R1/normal] Números negativos com quebra de ordem no meio
    r = can_arrange([-5, -1, -3, 0])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c11_r1():
    # [R1/normal] Mistura de negativos e positivos com quebra no índice 4
    r = can_arrange([-2, 0, 3, 10, 7, 12])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c12_r1():
    # [R1/normal] Quebra de ordem envolvendo o zero, com elementos depois que continuam crescentes
    r = can_arrange([1, 0, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Lista com um único elemento: não há elemento anterior, deve retornar -1
    r = can_arrange([7])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c14_r1():
    # [R1/fronteira] Lista vazia: não há elementos, deve retornar -1
    r = can_arrange([])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c15_r1():
    # [R1/fronteira] Quebra de ordem exatamente no segundo elemento (menor limite válido de índice 1)
    r = can_arrange([3, 2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Diferença mínima entre vizinhos (1 unidade) sem quebra, deve retornar -1
    r = can_arrange([10, 11, 12, 13])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c17_r1():
    # [R1/fronteira] Diferença mínima entre vizinhos com quebra de 1 unidade no fim
    r = can_arrange([10, 11, 12, 11])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c18_r1():
    # [R1/fronteira] Quebra de ordem no primeiro par e também em um par posterior: retorna o maior índice
    r = can_arrange([2, 1, 4, 3])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c19_r1():
    # [R1/fronteira] Valores grandes próximos entre si sem quebra de ordem
    r = can_arrange([1000, 1001, 1002])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c20_r1():
    # [R1/fronteira] Quebra de ordem com elementos iguais ao anterior fora do caso sem duplicatas: exercita limite de igualdade via valores quase repetidos
    r = can_arrange([1, 3, 2])
    assert type(r).__name__ == 'int'
    assert r == 2
