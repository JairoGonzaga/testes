"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef077_iscube."""

import math

import pytest

from alvo import iscube


def test_c1_r1():
    # [R1/normal] cubo perfeito positivo pequeno (1^3)
    r = iscube(1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] não é cubo (2)
    r = iscube(2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] cubo perfeito negativo (-1 = (-1)^3)
    r = iscube(-1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] cubo perfeito maior (4^3 = 64)
    r = iscube(64)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] zero é cubo de 0
    r = iscube(0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] não é cubo (180)
    r = iscube(180)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] cubo negativo de número maior (-8 = (-2)^3)
    r = iscube(-8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] não é cubo, perto de 8 (7)
    r = iscube(7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] não é cubo, perto de 8 (9)
    r = iscube(9)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] cubo perfeito 27 (3^3)
    r = iscube(27)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] não é cubo, negativo próximo de -27 (-26)
    r = iscube(-26)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] cubo negativo (-27 = (-3)^3)
    r = iscube(-27)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/normal] não é cubo (3)
    r = iscube(3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] não é cubo (-2)
    r = iscube(-2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] cubo de 5 (125), limite logo acima dos valores de exemplo
    r = iscube(125)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] não é cubo, logo abaixo de 125 (124)
    r = iscube(124)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] não é cubo, logo acima de 125 (126)
    r = iscube(126)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] cubo negativo de 5 (-125)
    r = iscube(-125)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/fronteira] não é cubo, logo acima de zero (1 é cubo, 2 não; testa vizinhança de 0 com valor 0+1 já coberto) -> usar 10
    r = iscube(10)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/fronteira] não é cubo, logo abaixo de zero (-10)
    r = iscube(-10)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/fronteira] não é cubo, logo acima de -1 (-2 já coberto; usar 1000 é cubo de 10)
    r = iscube(1000)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/fronteira] não é cubo, logo abaixo de 1000 (999)
    r = iscube(999)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c23_r1():
    # [R1/normal] não é cubo (100)
    r = iscube(100)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c24_r1():
    # [R1/normal] cubo negativo de 10 (-1000)
    r = iscube(-1000)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c25_r1():
    # [R1/normal] não é cubo (-100)
    r = iscube(-100)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c26_r1():
    # [R1/normal] não é cubo (6)
    r = iscube(6)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c27_r1():
    # [R1/normal] não é cubo (-6)
    r = iscube(-6)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c28_r1():
    # [R1/normal] cubo de 6 (216)
    r = iscube(216)
    assert type(r).__name__ == 'bool'
    assert r == True
