"""Testes gerados pela condição B (agente) para hef152_compare."""

import math

import pytest

from alvo import compare


def test_c1_r1():
    # [R1/normal] Todos os palpites corretos devem resultar em lista de zeros
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 5, 1]) == [0, 0, 0, 0, 0, 0]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: mistura de acertos e erros com diferença absoluta (primeiro exemplo)
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: segundo exemplo com diferenças absolutas maiores (inclui palpite negativo)
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


def test_c4_r1():
    # [R1/normal] Diferença absoluta quando o palpite é menor que o placar
    assert compare([10], [3]) == [7]


def test_c5_r1():
    # [R1/normal] Diferença absoluta quando o palpite é maior que o placar
    assert compare([3], [10]) == [7]


def test_c6_r1():
    # [R1/fronteira] Listas vazias (comprimentos iguais, zero) devem retornar lista vazia
    assert compare([], []) == []


def test_c7_r1():
    # [R1/fronteira] Lista de um único elemento correto retorna [0]
    assert compare([0], [0]) == [0]


def test_c8_r1():
    # [R1/fronteira] Placar e palpite negativos: diferença absoluta é calculada corretamente
    assert compare([-5], [-2]) == [3]


def test_c9_r1():
    # [R1/fronteira] Palpite igual ao placar com valores grandes resulta em 0
    assert compare([10**30], [10**30]) == [0]
