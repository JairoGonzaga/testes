"""Testes gerados pela condição B (agente) para hef005_intersperse."""

import math

import pytest

from alvo import intersperse


def test_c1_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia, sem inserir delimitador
    assert intersperse([], 4) == []


def test_c2_r1():
    # [R1/normal] Lista com três elementos deve inserir o delimitador entre cada par consecutivo
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento não possui pares consecutivos, logo o resultado é igual à entrada
    assert intersperse([7], 4) == [7]


def test_c4_r1():
    # [R1/normal] Lista com dois elementos deve ter exatamente um delimitador entre eles
    assert intersperse([1, 2], 9) == [1, 9, 2]


def test_c5_r1():
    # [R1/normal] O delimitador é inserido literalmente, mesmo quando igual a um dos elementos da lista
    assert intersperse([5, 5, 5], 5) == [5, 5, 5, 5, 5]


def test_c6_r1():
    # [R1/normal] Delimitador negativo é inserido como qualquer outro inteiro
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_c7_r1():
    # [R1/normal] Elementos negativos da lista são preservados na ordem original
    assert intersperse([-1, -2, -3], 0) == [-1, 0, -2, 0, -3]
