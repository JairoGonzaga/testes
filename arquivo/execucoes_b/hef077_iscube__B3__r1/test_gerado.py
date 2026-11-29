"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef077_iscube."""

import math

import pytest

from alvo import iscube


def test_c1_r1():
    # [R1/normal] cubo perfeito positivo pequeno (1^3) retorna True
    r = iscube(1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] não é cubo (2) retorna False
    r = iscube(2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] cubo perfeito negativo (-1^3) retorna True
    r = iscube(-1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] cubo perfeito 4^3=64 retorna True
    r = iscube(64)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/fronteira] zero é cubo (0^3) retorna True
    r = iscube(0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] 180 não é cubo retorna False
    r = iscube(180)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] logo abaixo do cubo 2^3=8 (7) retorna False
    r = iscube(7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] cubo 2^3=8 retorna True
    r = iscube(8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/fronteira] logo acima do cubo 2^3=8 (9) retorna False
    r = iscube(9)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] cubo negativo -2^3=-8 retorna True
    r = iscube(-8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] logo abaixo de -8 (-9) retorna False
    r = iscube(-9)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] logo acima de -8 (-7) retorna False
    r = iscube(-7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] cubo perfeito 3^3=27 retorna True
    r = iscube(27)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] cubo perfeito negativo -3^3=-27 retorna True
    r = iscube(-27)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] inteiro 10 não é cubo retorna False
    r = iscube(10)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] cubo 5^3=125 retorna True
    r = iscube(125)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] logo abaixo de 125 (124) retorna False
    r = iscube(124)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] logo acima de 125 (126) retorna False
    r = iscube(126)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] cubo negativo -5^3=-125 retorna True
    r = iscube(-125)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] inteiro 6 não é cubo retorna False
    r = iscube(6)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] inteiro -2 não é cubo retorna False
    r = iscube(-2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] cubo 6^3=216 retorna True
    r = iscube(216)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c23_r1():
    # [R1/normal] inteiro 100 não é cubo retorna False
    r = iscube(100)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c24_r1():
    # [R1/normal] inteiro 50 não é cubo retorna False
    r = iscube(50)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c25_r1():
    # [R1/normal] cubo negativo -4^3=-64 retorna True
    r = iscube(-64)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c26_r1():
    # [R1/normal] inteiro 28 não é cubo retorna False
    r = iscube(28)
    assert type(r).__name__ == 'bool'
    assert r == False
