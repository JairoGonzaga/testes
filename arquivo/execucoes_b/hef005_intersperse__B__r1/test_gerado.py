"""Testes gerados pela condição B (agente) para hef005_intersperse."""

import math

import pytest

from alvo import intersperse


def test_c1_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia, sem inserir delimitador
    assert intersperse([], 4) == []


def test_c2_r1():
    # [R1/normal] Lista com três elementos recebe o delimitador entre cada par consecutivo, conforme o exemplo da docstring
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento não possui pares consecutivos, logo nenhum delimitador deve ser inserido
    assert intersperse([7], 4) == [7]


def test_c4_r1():
    # [R1/normal] Lista com dois elementos recebe exatamente um delimitador entre eles
    assert intersperse([1, 2], 9) == [1, 9, 2]


def test_c5_r1():
    # [R1/normal] Delimitador negativo é inserido como qualquer outro inteiro
    assert intersperse([5, 6, 7], -1) == [5, -1, 6, -1, 7]


def test_c6_r1():
    # [R1/normal] Delimitador igual a zero é inserido normalmente entre os elementos
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_c7_r1():
    # [R1/normal] Elementos repetidos na lista são preservados na ordem original, com delimitador entre cada par
    assert intersperse([2, 2, 2], 3) == [2, 3, 2, 3, 2]
