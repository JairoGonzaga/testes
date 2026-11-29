"""Testes gerados pela condição B2 (agente v2) para hef032_find_zero."""

import math

import pytest

from alvo import find_zero


def test_c1_r1():
    # [R1/normal] Polinômio linear f(x)=1+2x do exemplo da docstring: zero em -0.5
    assert find_zero([1, 2]) == pytest.approx(-0.5)


def test_c2_r1():
    # [R1/normal] Polinômio cúbico (x-1)(x-2)(x-3) do exemplo da docstring; deve retornar um dos zeros (1.0 no exemplo)
    assert find_zero([-6, 11, -6, 1]) == pytest.approx(1.0)


def test_c3_r1():
    # [R1/normal] Linear f(x)=-4+2x, zero em 2.0
    assert find_zero([-4, 2]) == pytest.approx(2.0)


def test_c4_r1():
    # [R1/normal] Linear f(x)=6+3x, zero em -2.0
    assert find_zero([6, 3]) == pytest.approx(-2.0)


def test_c5_r1():
    # [R1/normal] Linear f(x)=10-5x, zero em 2.0
    assert find_zero([10, -5]) == pytest.approx(2.0)


def test_c6_r1():
    # [R1/normal] Linear f(x)=-1+4x, zero em 0.25
    assert find_zero([-1, 4]) == pytest.approx(0.25)


def test_c7_r1():
    # [R1/normal] Quadrático f(x)=x^2-4 com 4 coeficientes [-4,0,1,0]? (lista de tamanho par com maior coeficiente não nulo) — usando f(x)=-4+x^2 e coeficientes [-4, 0, 1, 0]: zero em 2.0 (ou -2.0); aceita-se o zero qu
    assert find_zero([-4, 0, 1, 0]) == pytest.approx(2.0)


def test_c8_r1():
    # [R1/normal] Cúbico (x-1)(x-2)(x-3) com coeficientes de ordem diferente em forma de quadrático de grau 3 usando 4 coeficientes: f(x)=-6+11x-6x^2+x^3 com coeficientes escalados por 2: [-12, 22, -12, 2]
    assert find_zero([-12, 22, -12, 2]) == pytest.approx(1.0)


def test_c9_r1():
    # [R1/normal] Linear com coeficiente líder negativo f(x)=3-6x, zero em 0.5
    assert find_zero([3, -6]) == pytest.approx(0.5)


def test_c10_r1():
    # [R1/normal] Linear com termo independente zero f(x)=0+5x, zero em 0.0
    assert find_zero([0, 5]) == pytest.approx(0.0)


def test_c11_r1():
    # [R1/normal] Linear f(x)=-7+1x, zero em 7.0
    assert find_zero([-7, 1]) == pytest.approx(7.0)


def test_c12_r1():
    # [R1/normal] Linear f(x)=2+0.5x, zero em -4.0
    assert find_zero([2, 0.5]) == pytest.approx(-4.0)


def test_c13_r1():
    # [R1/fronteira] Lista de comprimento mínimo par (2) com coeficiente líder não nulo, zero na origem: f(x)=0+1x
    assert find_zero([0, 1]) == pytest.approx(0.0)


def test_c14_r1():
    # [R1/fronteira] Coeficientes com maior coeficiente não nulo na última posição, zero em 1.0: f(x)=-1+1x
    assert find_zero([-1, 1]) == pytest.approx(1.0)


def test_c15_r1():
    # [R1/normal] Quártico de 4 coeficientes com zero em x=1: f(x)=-1+0x+0x^2+1x^3 (x^3-1), zero real em 1.0
    assert find_zero([-1, 0, 0, 1]) == pytest.approx(1.0)


def test_c16_r1():
    # [R1/normal] Cúbico (x-2)(x-3)(x-4)=-24+26x-9x^2+x^3, zero em 2.0
    assert find_zero([-24, 26, -9, 1]) == pytest.approx(2.0)


def test_c17_r1():
    # [R1/normal] Linear com coeficiente pequeno f(x)=1-0.5x, zero em 2.0
    assert find_zero([1, -0.5]) == pytest.approx(2.0)


def test_c18_r1():
    # [R1/normal] Linear f(x)=-9+3x, zero em 3.0
    assert find_zero([-9, 3]) == pytest.approx(3.0)


def test_c19_r1():
    # [R1/normal] Linear f(x)=12-4x, zero em 3.0
    assert find_zero([12, -4]) == pytest.approx(3.0)


def test_c20_r1():
    # [R1/normal] Linear f(x)=100+50x, zero em -2.0
    assert find_zero([100, 50]) == pytest.approx(-2.0)


def test_c21_r1():
    # [R1/invalida] Lista vazia: sem coeficientes não nulos, não há garantia de solução (fora das pré-condições)
    with pytest.raises(IndexError):
        find_zero([])
