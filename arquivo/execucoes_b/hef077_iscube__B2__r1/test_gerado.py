"""Testes gerados pela condição B2 (agente v2) para hef077_iscube."""

import math

import pytest

from alvo import iscube


def test_c1_r1():
    # [R1/normal] 1 é o cubo de 1 (1^3)
    assert iscube(1) == True


def test_c2_r1():
    # [R1/normal] 2 não é cubo de nenhum inteiro
    assert iscube(2) == False


def test_c3_r1():
    # [R1/normal] -1 é o cubo de -1 (inteiro negativo)
    assert iscube(-1) == True


def test_c4_r1():
    # [R1/normal] 64 é o cubo de 4
    assert iscube(64) == True


def test_c5_r1():
    # [R1/fronteira] 0 é o cubo de 0
    assert iscube(0) == True


def test_c6_r1():
    # [R1/normal] 180 não é cubo perfeito (5^3=125, 6^3=216)
    assert iscube(180) == False


def test_c7_r1():
    # [R1/normal] 8 é o cubo de 2
    assert iscube(8) == True


def test_c8_r1():
    # [R1/normal] 27 é o cubo de 3
    assert iscube(27) == True


def test_c9_r1():
    # [R1/normal] -8 é o cubo de -2
    assert iscube(-8) == True


def test_c10_r1():
    # [R1/normal] -27 é o cubo de -3
    assert iscube(-27) == True


def test_c11_r1():
    # [R1/normal] -2 não é cubo de inteiro
    assert iscube(-2) == False


def test_c12_r1():
    # [R1/normal] 3 não é cubo de inteiro
    assert iscube(3) == False


def test_c13_r1():
    # [R1/fronteira] 125 é o cubo de 5, logo cubo; limite superior da sequência próxima a 126
    assert iscube(125) == True


def test_c14_r1():
    # [R1/fronteira] 126 está entre 5^3=125 e 6^3=216, não é cubo
    assert iscube(126) == False


def test_c15_r1():
    # [R1/fronteira] 215 está logo abaixo de 6^3=216, não é cubo
    assert iscube(215) == False


def test_c16_r1():
    # [R1/fronteira] 216 é o cubo de 6
    assert iscube(216) == True


def test_c17_r1():
    # [R1/fronteira] -1 é cubo; -2 não é cubo (fronteira negativa)
    assert iscube(-125) == True


def test_c18_r1():
    # [R1/normal] 1000 é o cubo de 10
    assert iscube(1000) == True


def test_c19_r1():
    # [R1/normal] 999 não é cubo (entre 9^3=729 e 10^3=1000)
    assert iscube(999) == False


def test_c20_r1():
    # [R1/normal] -1000 é o cubo de -10
    assert iscube(-1000) == True


def test_c21_r1():
    # [R1/normal] 10^30 é (10^10)^3, cubo grande
    assert iscube(10**30) == True


def test_c22_r1():
    # [R1/normal] 10^30 + 1 não é cubo
    assert iscube(10**30 + 1) == False
