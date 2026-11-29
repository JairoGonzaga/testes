"""Testes gerados pela condição B (agente) para hef115_max_fill."""

import math

import pytest

from alvo import max_fill


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: grid 3x4 com capacidade 1 deve resultar em 6 descidas de balde
    assert max_fill([[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]], 1) == 6


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: grid 4x4 com capacidade 2 deve resultar em 5 descidas de balde
    assert max_fill([[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]], 2) == 5


def test_c3_r1():
    # [R1/normal] Exemplo 3 da especificação: grid sem água deve resultar em 0 descidas de balde
    assert max_fill([[0, 0, 0], [0, 0, 0]], 5) == 0


def test_c4_r1():
    # [R1/fronteira] Grid de uma única célula sem água retorna 0
    assert max_fill([[0]], 1) == 0


def test_c5_r1():
    # [R1/fronteira] Grid de uma única célula com água e capacidade 1 exige exatamente 1 descida
    assert max_fill([[1]], 1) == 1


def test_c6_r1():
    # [R1/fronteira] Capacidade máxima (10) com poço cheio de 10 unidades exige exatamente 1 descida
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 1


def test_c7_r1():
    # [R1/fronteira] Capacidade máxima (10) com 11 unidades em um poço exige 2 descidas (arredondamento para cima)
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 2


def test_c8_r1():
    # [R1/normal] Capacidade igual à quantidade de água de cada poço: uma descida por poço
    assert max_fill([[1, 1, 1], [1, 1, 1]], 3) == 2


def test_c9_r1():
    # [R1/normal] Poços sem água em nenhuma linha não contribuem para o total de descidas
    assert max_fill([[0, 0, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]], 1) == 1


def test_c10_r1():
    # [R1/fronteira] Grid 1x1 com água e capacidade máxima retorna 1
    assert max_fill([[1]], 10) == 1
