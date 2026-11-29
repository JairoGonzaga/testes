"""Testes gerados pela condição B2 (agente v2) para hef077_iscube."""

import math

import pytest

from alvo import iscube


def test_c1_r1():
    # [R1/normal] 1 é o cubo de 1 (1^3), deve retornar True
    assert iscube(1) == True


def test_c2_r1():
    # [R1/normal] 2 não é cubo de nenhum inteiro, deve retornar False
    assert iscube(2) == False


def test_c3_r1():
    # [R1/normal] -1 é o cubo de -1 (inteiro negativo), deve retornar True
    assert iscube(-1) == True


def test_c4_r1():
    # [R1/normal] 64 é o cubo de 4, deve retornar True
    assert iscube(64) == True


def test_c5_r1():
    # [R1/normal] 0 é o cubo de 0, deve retornar True
    assert iscube(0) == True


def test_c6_r1():
    # [R1/normal] 180 não é cubo perfeito (5^3=125, 6^3=216), deve retornar False
    assert iscube(180) == False


def test_c7_r1():
    # [R1/normal] -8 é o cubo de -2, deve retornar True
    assert iscube(-8) == True


def test_c8_r1():
    # [R1/normal] 27 é o cubo de 3, deve retornar True
    assert iscube(27) == True


def test_c9_r1():
    # [R1/normal] -27 é o cubo de -3, deve retornar True
    assert iscube(-27) == True


def test_c10_r1():
    # [R1/normal] 125 é o cubo de 5, deve retornar True
    assert iscube(125) == True


def test_c11_r1():
    # [R1/normal] -125 é o cubo de -5, deve retornar True
    assert iscube(-125) == True


def test_c12_r1():
    # [R1/normal] 3 não é cubo perfeito, deve retornar False
    assert iscube(3) == False


def test_c13_r1():
    # [R1/normal] -2 não é cubo perfeito, deve retornar False
    assert iscube(-2) == False


def test_c14_r1():
    # [R1/normal] 100 não é cubo perfeito (4^3=64, 5^3=125), deve retornar False
    assert iscube(100) == False


def test_c15_r1():
    # [R1/normal] 1000 é o cubo de 10, deve retornar True
    assert iscube(1000) == True


def test_c16_r1():
    # [R1/normal] -1000 é o cubo de -10, deve retornar True
    assert iscube(-1000) == True


def test_c17_r1():
    # [R1/fronteira] 1000 é cubo perfeito; 999 (imediatamente abaixo) não é, deve retornar False
    assert iscube(999) == False


def test_c18_r1():
    # [R1/fronteira] 1001 (imediatamente acima de 1000 cubo) não é cubo perfeito, deve retornar False
    assert iscube(1001) == False


def test_c19_r1():
    # [R1/fronteira] 63 (imediatamente abaixo de 64 cubo) não é cubo, deve retornar False
    assert iscube(63) == False


def test_c20_r1():
    # [R1/fronteira] 65 (imediatamente acima de 64 cubo) não é cubo, deve retornar False
    assert iscube(65) == False


def test_c21_r1():
    # [R1/fronteira] -64 é o cubo de -4, deve retornar True
    assert iscube(-64) == True


def test_c22_r1():
    # [R1/fronteira] -63 (imediatamente acima de -64 cubo) não é cubo, deve retornar False
    assert iscube(-63) == False


def test_c23_r1():
    # [R1/normal] 10^30 é o cubo de 10^10 (inteiro grande), deve retornar True
    assert iscube(10**30) == True


def test_c24_r1():
    # [R1/normal] 10^30 + 1 não é cubo perfeito, deve retornar False
    assert iscube(10**30 + 1) == False
