"""Testes gerados pela condição B (agente) para hef077_iscube."""

import math

import pytest

from alvo import iscube


def test_c1_r1():
    # [R1/normal] Cubo perfeito positivo (1 = 1^3) deve retornar True
    assert iscube(1) == True


def test_c2_r1():
    # [R1/normal] Inteiro que não é cubo (2) deve retornar False
    assert iscube(2) == False


def test_c3_r1():
    # [R1/normal] Cubo perfeito negativo (-1 = (-1)^3) deve retornar True
    assert iscube(-1) == True


def test_c4_r1():
    # [R1/normal] Cubo perfeito 64 = 4^3 deve retornar True
    assert iscube(64) == True


def test_c5_r1():
    # [R1/fronteira] Zero é cubo de 0 (0^3 = 0) e deve retornar True
    assert iscube(0) == True


def test_c6_r1():
    # [R1/normal] 180 não é cubo perfeito e deve retornar False
    assert iscube(180) == False


def test_c7_r1():
    # [R1/fronteira] Cubo perfeito negativo maior em módulo (-64 = (-4)^3) deve retornar True
    assert iscube(-64) == True


def test_c8_r1():
    # [R1/fronteira] Número próximo de um cubo (8 = 2^3 + ... não cubo; 9 não é cubo) deve retornar False
    assert iscube(9) == False


def test_c9_r1():
    # [R1/fronteira] Número imediatamente abaixo de um cubo (26 = 3^3 - 1) deve retornar False
    assert iscube(26) == False


def test_c10_r1():
    # [R1/normal] Cubo de inteiro grande (10^3 = 1000) deve retornar True
    assert iscube(1000) == True


def test_c11_r1():
    # [R1/normal] Cubo de inteiro muito grande (10^30 = (10^10)^3) deve retornar True
    assert iscube(10**30) == True


def test_c12_r1():
    # [R1/normal] Inteiro grande que não é cubo (10^30 + 1) deve retornar False
    assert iscube(10**30 + 1) == False
