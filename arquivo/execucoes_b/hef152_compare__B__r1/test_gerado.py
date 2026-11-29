"""Testes gerados pela condição B (agente) para hef152_compare."""

import math

import pytest

from alvo import compare


def test_c1_r1():
    # [R1/normal] Palpites todos corretos devem retornar lista de zeros (exemplo 1 da docstring, parte de acertos)
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 5, 1]) == [0, 0, 0, 0, 0, 0]


def test_c2_r1():
    # [R1/normal] Exemplo 1 da docstring: acertos geram 0 e erros geram diferença absoluta
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_c3_r1():
    # [R1/normal] Exemplo 2 da docstring: diferença absoluta com palpite maior e menor que o placar
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


def test_c4_r1():
    # [R1/normal] Palpite maior que o placar deve retornar a diferença absoluta (positiva)
    assert compare([2], [7]) == [5]


def test_c5_r1():
    # [R1/normal] Palpite menor que o placar deve retornar a diferença absoluta (positiva)
    assert compare([7], [2]) == [5]


def test_c6_r1():
    # [R1/normal] Placar e palpite negativos devem usar diferença absoluta
    assert compare([-3], [-8]) == [5]


def test_c7_r1():
    # [R1/fronteira] Listas vazias (comprimento zero, mesmo comprimento) devem retornar lista vazia
    assert compare([], []) == []


def test_c8_r1():
    # [R1/fronteira] Lista de único elemento correto retorna [0]
    assert compare([0], [0]) == [0]


def test_c9_r1():
    # [R1/fronteira] Diferença de 1 unidade no limite entre acerto e erro
    assert compare([10], [11]) == [1]


def test_c10_r1():
    # [R1/fronteira] Valores grandes: diferença absoluta é calculada corretamente sem overflow
    assert compare([0], [10**30]) == [10**30]
