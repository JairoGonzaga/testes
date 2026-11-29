"""Testes gerados pela condição B (agente) para hef077_iscube."""

import math

import pytest

from alvo import iscube


def test_c1_r1():
    # [R1/normal] Inteiro positivo que é cubo perfeito (1 = 1^3) deve retornar True
    assert iscube(1) == True


def test_c2_r1():
    # [R1/normal] Inteiro positivo que não é cubo perfeito (2) deve retornar False
    assert iscube(2) == False


def test_c3_r1():
    # [R1/normal] Inteiro negativo que é cubo perfeito (-1 = (-1)^3) deve retornar True
    assert iscube(-1) == True


def test_c4_r1():
    # [R1/normal] Cubo perfeito maior (64 = 4^3) deve retornar True
    assert iscube(64) == True


def test_c5_r1():
    # [R1/fronteira] Zero é cubo de inteiro (0 = 0^3) e deve retornar True
    assert iscube(0) == True


def test_c6_r1():
    # [R1/normal] Inteiro que não é cubo perfeito (180) deve retornar False
    assert iscube(180) == False


def test_c7_r1():
    # [R1/fronteira] Menor cubo negativo com módulo acima de 1 (-8 = (-2)^3) deve retornar True
    assert iscube(-8) == True


def test_c8_r1():
    # [R1/fronteira] Inteiro negativo que não é cubo (-2) deve retornar False
    assert iscube(-2) == False


def test_c9_r1():
    # [R1/fronteira] Quadrado perfeito grande que não é cubo (1000001 é próximo de 100^3 mas não é cubo) deve retornar False
    assert iscube(1000001) == False


def test_c10_r1():
    # [R1/normal] Cubo perfeito grande (1000000 = 100^3) deve retornar True
    assert iscube(1000000) == True
