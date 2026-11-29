"""Testes gerados pela condição B (agente) para hef021_rescale_to_unit."""

import math

import pytest

from alvo import rescale_to_unit


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista crescente com passo constante deve ser reescalada para [0,1] linearmente
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_c2_r1():
    # [R1/fronteira] Lista com exatamente dois elementos: o menor vira 0 e o maior vira 1
    assert rescale_to_unit([2.0, 10.0]) == [0.0, 1.0]


def test_c3_r1():
    # [R1/normal] Menor valor na primeira posição e maior no meio: transformação linear preserva a ordem relativa
    assert rescale_to_unit([0.0, 5.0, 10.0]) == [0.0, 0.5, 1.0]


def test_c4_r1():
    # [R1/normal] Valores fora de ordem: a transformação não depende da ordem de entrada, apenas do mínimo e máximo
    assert rescale_to_unit([5.0, 1.0, 3.0]) == [1.0, 0.0, 0.5]


def test_c5_r1():
    # [R1/normal] Valores negativos: o menor (negativo) deve virar 0 e o maior deve virar 1
    assert rescale_to_unit([-10.0, -5.0, 0.0]) == [0.0, 0.5, 1.0]


def test_c6_r1():
    # [R1/normal] Valores decimais com mínimo e máximo não inteiros
    assert rescale_to_unit([0.5, 1.5, 2.5]) == [0.0, 0.5, 1.0]


def test_c7_r1():
    # [R1/normal] Lista com elementos repetidos entre o mínimo e o máximo mantém valores proporcionais
    assert rescale_to_unit([1.0, 3.0, 3.0, 5.0]) == [0.0, 0.5, 0.5, 1.0]
