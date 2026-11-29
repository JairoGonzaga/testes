"""Testes gerados pela condição B (agente) para hef115_max_fill."""

import math

import pytest

from alvo import max_fill


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: grade 3x4 com capacidade 1 deve resultar em 6 descidas de balde
    assert max_fill([[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]], 1) == 6


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: grade 4x4 com capacidade 2 deve resultar em 5 descidas de balde
    assert max_fill([[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]], 2) == 5


def test_c3_r1():
    # [R1/normal] Exemplo 3 da especificação: grade sem água deve resultar em 0 descidas de balde
    assert max_fill([[0, 0, 0], [0, 0, 0]], 5) == 0


def test_c4_r1():
    # [R1/fronteira] Grade mínima 1x1 com um único 0 e capacidade mínima: nenhuma água, zero descidas
    assert max_fill([[0]], 1) == 0


def test_c5_r1():
    # [R1/fronteira] Grade mínima 1x1 com uma unidade de água e capacidade 1: uma única descida
    assert max_fill([[1]], 1) == 1


def test_c6_r1():
    # [R1/fronteira] Capacidade máxima (10) com poço cheio de 10 unidades em uma única linha: uma descida
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 1


def test_c7_r1():
    # [R1/fronteira] Capacidade máxima (10) com 11 unidades de água em uma linha: duas descidas são necessárias
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 2


def test_c8_r1():
    # [R1/fronteira] Capacidade 1 com cada poço de uma unidade: uma descida por unidade de água
    assert max_fill([[1, 1], [1, 1]], 1) == 4


def test_c9_r1():
    # [R1/normal] Cada poço (linha) é esvaziado independentemente: linha com 3 unidades e capacidade 2 gera 2 descidas, linha com 1 unidade gera 1
    assert max_fill([[1, 1, 1], [1, 0, 0]], 2) == 3


def test_c10_r1():
    # [R1/fronteira] Grade com uma única linha e capacidade maior que a quantidade de água: uma descida
    assert max_fill([[1, 0, 1, 0, 0, 1]], 10) == 1


def test_c11_r1():
    # [R1/normal] Grade com apenas zeros em qualquer dimensão e capacidade alta retorna zero
    assert max_fill([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], 10) == 0
