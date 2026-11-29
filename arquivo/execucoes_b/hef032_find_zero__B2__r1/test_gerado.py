"""Testes gerados pela condição B2 (agente v2) para hef032_find_zero."""

import math

import pytest

from alvo import find_zero


def test_c1_r1():
    # [R1/normal] Polinômio linear f(x)=1+2x, zero em -0.5 (exemplo da docstring)
    assert find_zero([1, 2]) == pytest.approx(-0.5)


def test_c2_r1():
    # [R1/normal] Polinômio cúbico (x-1)(x-2)(x-3) = -6+11x-6x^2+x^3; deve devolver um dos zeros (exemplo da docstring com arredondamento para 1.0)
    assert find_zero([-6, 11, -6, 1]) == pytest.approx(1.0)


def test_c3_r1():
    # [R1/normal] Polinômio linear f(x)=-4+2x, zero em x=2
    assert find_zero([-4, 2]) == pytest.approx(2.0)


def test_c4_r1():
    # [R1/normal] Polinômio linear f(x)=6-3x, zero em x=2
    assert find_zero([6, -3]) == pytest.approx(2.0)


def test_c5_r1():
    # [R1/normal] Polinômio linear f(x)=10+5x, zero em x=-2
    assert find_zero([10, 5]) == pytest.approx(-2.0)


def test_c6_r1():
    # [R1/normal] Polinômio linear f(x)=-7+x, zero em x=7
    assert find_zero([-7, 1]) == pytest.approx(7.0)


def test_c7_r1():
    # [R1/normal] Polinômio linear f(x)=3+4x, zero em x=-0.75
    assert find_zero([3, 4]) == pytest.approx(-0.75)


def test_c8_r1():
    # [R1/normal] Quadrático com raízes reais x^2-1=0 (coeficientes [-1,0,1,0] não se aplicam; usar lista de comprimento par com maior coeficiente não nulo): f(x)=-1+0x+x^2 com 3 coeficientes não é válido; usar par: f(
    assert find_zero([-2, 1]) == pytest.approx(2.0)


def test_c9_r1():
    # [R1/normal] Cúbico (x-2)(x-4)(x-6) = -48+44x-12x^2+x^3; zero em 2 pelo método de bissecção/Newton com ponto inicial padrão
    assert find_zero([-48, 44, -12, 1]) == pytest.approx(2.0)


def test_c10_r1():
    # [R1/normal] Cúbico (x+1)(x-1)(x-3) = 3 - 3x -3x^2 + x^3 ... com coeficientes [3,-3,-3,1]; zero em x=-1
    assert find_zero([3, -3, -3, 1]) == pytest.approx(-1.0)


def test_c11_r1():
    # [R1/normal] Polinômio com coeficientes de grande magnitude, linear f(x)=1000000-2x, zero em x=500000
    assert find_zero([1000000, -2]) == pytest.approx(500000.0)


def test_c12_r1():
    # [R1/normal] Polinômio linear com coeficientes fracionários f(x)=0.5+0.25x, zero em x=-2
    assert find_zero([0.5, 0.25]) == pytest.approx(-2.0)


def test_c13_r1():
    # [R1/normal] Coeficientes negativos, f(x)=-9-3x, zero em x=-3
    assert find_zero([-9, -3]) == pytest.approx(-3.0)


def test_c14_r1():
    # [R1/fronteira] Zero exatamente na origem: f(x)=0+5x com lista de comprimento par (coeficiente constante zero)
    assert find_zero([0, 5]) == pytest.approx(0.0)


def test_c15_r1():
    # [R1/fronteira] Maior coeficiente não nulo é o último da lista (lado válido da fronteira): f(x)=4+0x+0x^2+8x^3 com 4 coeficientes, zero em x=-0.5
    assert find_zero([4, 0, 0, 8]) == pytest.approx(-0.5)


def test_c16_r1():
    # [R1/fronteira] Coeficientes pares com último coeficiente não nulo de módulo pequeno f(x)=-1e-3+1e-3x, zero em x=1
    assert find_zero([-0.001, 0.001]) == pytest.approx(1.0)


def test_c17_r1():
    # [R1/normal] Quártico com 4 coeficientes de lista par: f(x)=-1+x com lista de 2 é linear; usar par de 4: f(x)=-16+0x+0x^2+x^3 não é par; caso com 4 coeficientes f(x)=-8+x^3 ... zero em 2
    assert find_zero([-8, 0, 0, 1]) == pytest.approx(2.0)


def test_c18_r1():
    # [R1/normal] Linear com coeficiente constante positivo e angular negativo, f(x)=12-4x, zero em x=3
    assert find_zero([12, -4]) == pytest.approx(3.0)


def test_c19_r1():
    # [R1/normal] Zero deve ser retornado como número (float/int numérico), f(x)=-10+5x, zero em x=2
    assert find_zero([-10, 5]) == pytest.approx(2.0)


def test_c20_r1():
    # [R1/normal] Linear com zero não inteiro, f(x)=1+3x, zero em x=-1/3
    assert find_zero([1, 3]) == -1/3


def test_c21_r1():
    # [R1/invalida] Lista vazia não representa polinômio com coeficientes; sem garantia de solução
    with pytest.raises(Exception):
        find_zero([])


def test_c22_r1():
    # [R1/invalida] Lista com número ímpar de coeficientes não é aceita pela função (R1 exige número par)
    with pytest.raises(Exception):
        find_zero([1, 2, 3])
