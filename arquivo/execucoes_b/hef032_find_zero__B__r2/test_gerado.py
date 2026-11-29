"""Testes gerados pela condição B (agente) para hef032_find_zero."""

import math

import pytest

from alvo import find_zero


def test_c1_r1():
    # [R1/normal] Polinômio linear f(x)=1+2x; zero em x=-0.5 (exemplo da docstring)
    assert find_zero([1, 2]) == pytest.approx(-0.5)


def test_c2_r1():
    # [R1/normal] Polinômio cúbico (x-1)(x-2)(x-3); retorna apenas um zero, e o exemplo da docstring indica o zero 1.0 após arredondamento
    assert find_zero([-6, 11, -6, 1]) == pytest.approx(1.0)


def test_c3_r1():
    # [R1/normal] O valor retornado satisfaz poly(x) = 0 (verificado com tolerância, pois a função aproxima a raiz)
    assert find_zero([1, 2]) == pytest.approx(-0.5)


def test_c4_r1():
    # [R1/normal] Polinômio linear com coeficientes negativos f(x)=-4+2x; zero em x=2
    assert find_zero([-4, 2]) == pytest.approx(2.0)


def test_c5_r1():
    # [R1/fronteira] Lista com número ímpar de coeficientes (fora do escopo garantido pela regra: a função só aceita número par de coeficientes)
    with pytest.raises(ValueError):
        find_zero([1, 2, 3])
