"""Testes gerados pela condição B (agente) para hef139_special_factorial."""

import math

import pytest

from alvo import special_factorial


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: special_factorial(4) = 4! * 3! * 2! * 1! = 24 * 6 * 2 * 1 = 288
    assert special_factorial(4) == 288


def test_c2_r1():
    # [R1/fronteira] Menor valor válido (n = 1): apenas 1! = 1
    assert special_factorial(1) == 1


def test_c3_r1():
    # [R1/normal] n = 2: 2! * 1! = 2
    assert special_factorial(2) == 2


def test_c4_r1():
    # [R1/normal] n = 3: 3! * 2! * 1! = 6 * 2 * 1 = 12
    assert special_factorial(3) == 12


def test_c5_r1():
    # [R1/normal] n = 5: 5! * 4! * 3! * 2! * 1! = 120 * 24 * 6 * 2 * 1 = 34560
    assert special_factorial(5) == 34560


def test_c6_r1():
    # [R1/normal] n = 6 com resultado grande, verificando multiplicação de todos os fatoriais
    assert special_factorial(6) == 24883200


def test_c7_r1():
    # [R1/invalida] n = 0 está fora do domínio (a regra exige n > 0); deve sinalizar erro
    with pytest.raises(ValueError):
        special_factorial(0)


def test_c8_r1():
    # [R1/invalida] n negativo está fora do domínio (a regra exige n > 0)
    with pytest.raises(ValueError):
        special_factorial(-1)
