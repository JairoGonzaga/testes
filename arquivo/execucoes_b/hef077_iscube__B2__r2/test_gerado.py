"""Testes gerados pela condição B2 (agente v2) para hef077_iscube."""

import math

import pytest

from alvo import iscube


def test_c1_r1():
    # [R1/normal] 1 é cubo perfeito (1^3) e deve retornar True
    assert iscube(1) == True


def test_c2_r1():
    # [R1/normal] 2 não é cubo de inteiro e deve retornar False
    assert iscube(2) == False


def test_c3_r1():
    # [R1/normal] -1 é cubo de inteiro negativo ((-1)^3) e deve retornar True
    assert iscube(-1) == True


def test_c4_r1():
    # [R1/normal] 64 é cubo perfeito (4^3) e deve retornar True
    assert iscube(64) == True


def test_c5_r1():
    # [R1/fronteira] 0 é cubo de inteiro (0^3) e deve retornar True
    assert iscube(0) == True


def test_c6_r1():
    # [R1/normal] 180 não é cubo de inteiro e deve retornar False
    assert iscube(180) == False


def test_c7_r1():
    # [R1/normal] 8 é cubo perfeito (2^3) e deve retornar True
    assert iscube(8) == True


def test_c8_r1():
    # [R1/normal] 27 é cubo perfeito (3^3) e deve retornar True
    assert iscube(27) == True


def test_c9_r1():
    # [R1/normal] -8 é cubo de inteiro negativo ((-2)^3) e deve retornar True
    assert iscube(-8) == True


def test_c10_r1():
    # [R1/normal] -27 é cubo de inteiro negativo ((-3)^3) e deve retornar True
    assert iscube(-27) == True


def test_c11_r1():
    # [R1/normal] -2 não é cubo de inteiro e deve retornar False
    assert iscube(-2) == False


def test_c12_r1():
    # [R1/fronteira] 7 está logo abaixo do cubo 8 e não é cubo, deve retornar False
    assert iscube(7) == False


def test_c13_r1():
    # [R1/fronteira] 9 está logo acima do cubo 8 e não é cubo, deve retornar False
    assert iscube(9) == False


def test_c14_r1():
    # [R1/fronteira] -7 está logo acima do cubo -8 e não é cubo, deve retornar False
    assert iscube(-7) == False


def test_c15_r1():
    # [R1/fronteira] -9 está logo abaixo do cubo -8 e não é cubo, deve retornar False
    assert iscube(-9) == False


def test_c16_r1():
    # [R1/normal] 1000 é cubo perfeito (10^3) e deve retornar True
    assert iscube(1000) == True


def test_c17_r1():
    # [R1/normal] -1000 é cubo perfeito negativo ((-10)^3) e deve retornar True
    assert iscube(-1000) == True


def test_c18_r1():
    # [R1/normal] 999 não é cubo de inteiro (entre 9^3=729 e 10^3=1000) e deve retornar False
    assert iscube(999) == False


def test_c19_r1():
    # [R1/normal] 125 é cubo perfeito (5^3) e deve retornar True
    assert iscube(125) == True


def test_c20_r1():
    # [R1/normal] 100 não é cubo de inteiro e deve retornar False
    assert iscube(100) == False


def test_c21_r1():
    # [R1/normal] -64 é cubo de inteiro negativo ((-4)^3) e deve retornar True
    assert iscube(-64) == True


def test_c22_r1():
    # [R1/normal] -100 não é cubo de inteiro e deve retornar False
    assert iscube(-100) == False


def test_c23_r1():
    # [R1/normal] 3 não é cubo de inteiro e deve retornar False
    assert iscube(3) == False
