"""Testes gerados pela condição B (agente) para hef021_rescale_to_unit."""

import math

import pytest

from alvo import rescale_to_unit


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista crescente com passo uniforme é reescalada para [0, 0.25, 0.5, 0.75, 1.0]
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_c2_r1():
    # [R1/normal] Lista com exatamente dois elementos: o menor vira 0 e o maior vira 1
    assert rescale_to_unit([2.0, 6.0]) == [0.0, 1.0]


def test_c3_r1():
    # [R1/normal] Menor valor na posição central e maior nas extremidades: a transformação linear preserva a ordem relativa dos valores
    assert rescale_to_unit([5.0, 1.0, 3.0]) == [1.0, 0.0, 0.5]


def test_c4_r1():
    # [R1/fronteira] Valores negativos: o menor (-10) torna-se 0 e o maior (10) torna-se 1, com os intermediários escalados linearmente
    assert rescale_to_unit([-10.0, 0.0, 10.0]) == [0.0, 0.5, 1.0]


def test_c5_r1():
    # [R1/fronteira] Elementos repetidos no mínimo e no máximo: todas as ocorrências do menor viram 0 e do maior viram 1
    assert rescale_to_unit([3.0, 3.0, 7.0, 7.0, 5.0]) == [0.0, 0.0, 1.0, 1.0, 0.5]
