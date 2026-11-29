"""Testes gerados pela condição B (agente) para hef067_fruit_distribution."""

import math

import pytest

from alvo import fruit_distribution


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 19 frutas, 5 maçãs e 6 laranjas resultam em 8 mangas
    assert fruit_distribution('5 apples and 6 oranges', 19) == 8


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com zero maçãs: 3 frutas, 0 maçãs e 1 laranja resultam em 2 mangas
    assert fruit_distribution('0 apples and 1 oranges', 3) == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com total grande: 100 frutas, 2 maçãs e 3 laranjas resultam em 95 mangas
    assert fruit_distribution('2 apples and 3 oranges', 100) == 95


def test_c4_r1():
    # [R1/normal] Exemplo da docstring em que maçãs e laranjas somam quase o total: 120 frutas, 100 maçãs e 1 laranja resultam em 19 mangas
    assert fruit_distribution('100 apples and 1 oranges', 120) == 19


def test_c5_r1():
    # [R1/fronteira] Quando maçãs e laranjas são zero, todas as frutas do total são mangas
    assert fruit_distribution('0 apples and 0 oranges', 7) == 7


def test_c6_r1():
    # [R1/fronteira] Quando maçãs e laranjas ocupam todo o total, não há mangas na cesta
    assert fruit_distribution('4 apples and 6 oranges', 10) == 0


def test_c7_r1():
    # [R1/fronteira] Total zero com zero maçãs e zero laranjas resulta em zero mangas
    assert fruit_distribution('0 apples and 0 oranges', 0) == 0
