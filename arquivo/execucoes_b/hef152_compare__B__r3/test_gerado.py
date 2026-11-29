"""Testes gerados pela condição B (agente) para hef152_compare."""

import math

import pytest

from alvo import compare


def test_c1_r1():
    # [R1/normal] Todos os palpites corretos devem retornar uma lista de zeros do mesmo tamanho (exemplo da docstring)
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_c2_r1():
    # [R1/normal] Segundo exemplo da docstring, com diferenças absolutas variadas e palpites negativos
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


def test_c3_r1():
    # [R1/normal] Todos os palpites corretos resultam em lista apenas de zeros
    assert compare([7, 8, 9], [7, 8, 9]) == [0, 0, 0]


def test_c4_r1():
    # [R1/normal] Todos os palpites errados: o valor é a diferença absoluta (palpite maior que o placar)
    assert compare([1, 2, 3], [4, 5, 6]) == [3, 3, 3]


def test_c5_r1():
    # [R1/normal] Todos os palpites errados: o valor é a diferença absoluta (palpite menor que o placar)
    assert compare([4, 5, 6], [1, 2, 3]) == [3, 3, 3]


def test_c6_r1():
    # [R1/fronteira] Listas vazias devem retornar lista vazia
    assert compare([], []) == []


def test_c7_r1():
    # [R1/fronteira] Lista com um único elemento correto retorna [0]
    assert compare([5], [5]) == [0]


def test_c8_r1():
    # [R1/fronteira] Lista com um único elemento errado retorna a diferença absoluta
    assert compare([5], [-5]) == [10]


def test_c9_r1():
    # [R1/fronteira] Placar e palpite zero, ambos iguais, resultam em 0
    assert compare([0], [0]) == [0]


def test_c10_r1():
    # [R1/fronteira] Diferença absoluta com placar negativo e palpite positivo
    assert compare([-3], [3]) == [6]


def test_c11_r1():
    # [R1/fronteira] Valores grandes: a diferença absoluta deve ser exata
    assert compare([10**30], [0]) == [10**30]
