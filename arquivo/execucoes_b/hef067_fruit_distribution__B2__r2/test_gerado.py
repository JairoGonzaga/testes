"""Testes gerados pela condição B2 (agente v2) para hef067_fruit_distribution."""

import math

import pytest

from alvo import fruit_distribution


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 19 frutas, 5 maçãs e 6 laranjas resulta em 8 mangas
    assert fruit_distribution('5 apples and 6 oranges', 19) == 8


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 3 frutas, 0 maçãs e 1 laranja resulta em 2 mangas
    assert fruit_distribution('0 apples and 1 oranges', 3) == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 100 frutas, 2 maçãs e 3 laranjas resulta em 95 mangas
    assert fruit_distribution('2 apples and 3 oranges', 100) == 95


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 120 frutas, 100 maçãs e 1 laranja resulta em 19 mangas
    assert fruit_distribution('100 apples and 1 oranges', 120) == 19


def test_c5_r1():
    # [R1/normal] Cesto com apenas maçãs e laranjas zeradas: todas as frutas são mangas
    assert fruit_distribution('0 apples and 0 oranges', 10) == 10


def test_c6_r1():
    # [R1/normal] Cesto em que maçãs e laranjas somam exatamente o total: nenhuma manga
    assert fruit_distribution('4 apples and 6 oranges', 10) == 0


def test_c7_r1():
    # [R1/normal] Distribuição com mais laranjas que maçãs
    assert fruit_distribution('1 apples and 9 oranges', 15) == 5


def test_c8_r1():
    # [R1/normal] Distribuição com mais maçãs que laranjas
    assert fruit_distribution('9 apples and 1 oranges', 15) == 5


def test_c9_r1():
    # [R1/normal] Total grande com poucas maçãs e laranjas
    assert fruit_distribution('1 apples and 1 oranges', 1000) == 998


def test_c10_r1():
    # [R1/normal] Valores grandes de maçãs e laranjas com total suficiente
    assert fruit_distribution('500 apples and 300 oranges', 1000) == 200


def test_c11_r1():
    # [R1/normal] Cesto com uma única fruta de cada tipo e total 3
    assert fruit_distribution('1 apples and 1 oranges', 3) == 1


def test_c12_r1():
    # [R1/normal] Cesto com uma maçã, nenhuma laranja e total 2
    assert fruit_distribution('1 apples and 0 oranges', 2) == 1


def test_c13_r1():
    # [R1/normal] Cesto com nenhuma maçã, uma laranja e total 2
    assert fruit_distribution('0 apples and 1 oranges', 2) == 1


def test_c14_r1():
    # [R1/fronteira] Total igual à soma das frutas informadas, limite inferior de mangas (zero)
    assert fruit_distribution('0 apples and 0 oranges', 0) == 0


def test_c15_r1():
    # [R1/fronteira] Total um acima da soma de maçãs e laranjas: exatamente uma manga
    assert fruit_distribution('5 apples and 5 oranges', 11) == 1


def test_c16_r1():
    # [R1/fronteira] Total igual à soma de maçãs e laranjas: zero mangas, limite inferior
    assert fruit_distribution('5 apples and 5 oranges', 10) == 0


def test_c17_r1():
    # [R1/fronteira] Total um abaixo da soma: resultado negativo previsto pela fórmula n - a - o
    assert fruit_distribution('5 apples and 5 oranges', 9) == -1


def test_c18_r1():
    # [R1/fronteira] Maçãs no limite de zero, laranjas um acima de zero
    assert fruit_distribution('0 apples and 2 oranges', 5) == 3


def test_c19_r1():
    # [R1/fronteira] Laranjas no limite de zero, maçãs um acima de zero
    assert fruit_distribution('2 apples and 0 oranges', 5) == 3


def test_c20_r1():
    # [R1/normal] Total com valor muito grande, usando inteiro além de 2^31
    assert fruit_distribution('1 apples and 2 oranges', 10**12) == 10**12 - 3
