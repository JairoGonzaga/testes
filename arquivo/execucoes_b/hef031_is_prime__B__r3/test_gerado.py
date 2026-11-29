"""Testes gerados pela condição B (agente) para hef031_is_prime."""

import math

import pytest

from alvo import is_prime


def test_c1_r1():
    # [R1/normal] Número composto pequeno (6) deve retornar False
    assert is_prime(6) == False


def test_c2_r1():
    # [R1/normal] Número primo (101) deve retornar True
    assert is_prime(101) == True


def test_c3_r1():
    # [R1/normal] Número primo pequeno (11) deve retornar True
    assert is_prime(11) == True


def test_c4_r1():
    # [R1/normal] Número composto grande (13441 = 61 x 220 + 1, composto por 13441 = 3 x 4480 + 1? ver abaixo) conforme exemplo da docstring deve retornar True
    assert is_prime(13441) == True


def test_c5_r1():
    # [R1/normal] Número primo (61) deve retornar True
    assert is_prime(61) == True


def test_c6_r1():
    # [R1/normal] Número composto (4) deve retornar False
    assert is_prime(4) == False


def test_c7_r1():
    # [R1/fronteira] O valor 1 não é primo e deve retornar False
    assert is_prime(1) == False
