"""Testes gerados pela condição B (agente) para hef005_intersperse."""

import math

import pytest

from alvo import intersperse


def test_c1_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia, sem inserir nenhum delimitador
    assert intersperse([], 4) == []


def test_c2_r1():
    # [R1/normal] Lista com três elementos deve intercalar o delimitador entre cada par consecutivo
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento não possui pares consecutivos, logo o retorno é a própria lista sem delimitador
    assert intersperse([7], 4) == [7]


def test_c4_r1():
    # [R1/fronteira] Lista com dois elementos deve ter exatamente um delimitador entre eles
    assert intersperse([5, 6], 0) == [5, 0, 6]


def test_c5_r1():
    # [R1/normal] Delimitador negativo deve ser inserido como qualquer outro inteiro
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_c6_r1():
    # [R1/normal] Elementos repetidos na entrada devem ser preservados na ordem original, com delimitadores entre eles
    assert intersperse([2, 2, 2], 9) == [2, 9, 2, 9, 2]
