"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef077_iscube."""

import math

import pytest

from alvo import iscube


def test_c1_r1():
    # [R1/normal] cubo perfeito positivo pequeno (1 = 1^3)
    r = iscube(1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] não é cubo (2)
    r = iscube(2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] cubo negativo (-1 = (-1)^3)
    r = iscube(-1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] cubo perfeito maior (64 = 4^3)
    r = iscube(64)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/fronteira] zero é cubo (0 = 0^3)
    r = iscube(0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] não é cubo (180)
    r = iscube(180)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] logo abaixo de 8 (2^3): 7 não é cubo
    r = iscube(7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] cubo 8 = 2^3, logo acima de 7
    r = iscube(8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/fronteira] logo acima de 8: 9 não é cubo
    r = iscube(9)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] logo acima de -8 (-2^3): -9 não é cubo
    r = iscube(-9)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/fronteira] cubo negativo -8 = (-2)^3
    r = iscube(-8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/fronteira] logo abaixo de -8: -7 não é cubo
    r = iscube(-7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] cubo perfeito 27 = 3^3
    r = iscube(27)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] não é cubo (26)
    r = iscube(26)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] cubo negativo -27 = (-3)^3
    r = iscube(-27)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] cubo 125 = 5^3
    r = iscube(125)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/normal] não é cubo (124)
    r = iscube(124)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] não é cubo, quadrado perfeito (4)
    r = iscube(4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] não é cubo, quadrado perfeito negativo (-4)
    r = iscube(-4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] cubo negativo -64 = (-4)^3
    r = iscube(-64)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] cubo 1000 = 10^3
    r = iscube(1000)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] não é cubo (999)
    r = iscube(999)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c23_r1():
    # [R1/normal] não é cubo, 1 é cubo mas 3 não
    r = iscube(3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c24_r1():
    # [R1/normal] cubo negativo -1000 = (-10)^3
    r = iscube(-1000)
    assert type(r).__name__ == 'bool'
    assert r == True
