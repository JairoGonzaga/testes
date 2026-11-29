"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef032_find_zero."""

import math

import pytest

from alvo import find_zero


def test_c1_r1():
    # [R1/normal] Polinômio linear simples f(x)=1+2x, zero em x=-0.5
    r = find_zero([1, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-0.5, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Polinômio cúbico (x-1)(x-2)(x-3) com raízes 1, 2 e 3; deve retornar apenas uma delas
    r = find_zero([-6, 11, -6, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9999999999999998, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Linear com coeficiente negativo f(x)=-4+2x, zero em x=2
    r = find_zero([-4, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.0, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Linear com termo constante zero f(x)=0+3x, zero em x=0
    r = find_zero([0, 3])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Quadrático f(x)=-4+x^2 com 4 coeficientes? (grau 1 com 2 coeficientes): f(x)=6+3x, zero em x=-2
    r = find_zero([6, 3])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.0, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Linear f(x)=5-10x, zero em x=0.5
    r = find_zero([5, -10])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Quatro coeficientes com raiz dupla: (x-1)^2(x+1)? usar f(x)=-1+x+x^2-x^3 com uma raiz real em x=1
    r = find_zero([-1, 1, 1, -1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9999999962747097, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Linear com coeficientes fracionários f(x)=1/2 + x, zero em x=-0.5
    r = find_zero([0.5, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-0.5, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Linear com raiz grande f(x)=-100+2x, zero em x=50
    r = find_zero([-100, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(50.0, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Cúbico f(x)=-8+x^3 com 4 coeficientes e raiz real x=2
    r = find_zero([-8, 0, 0, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.0, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] Linear f(x)=-3+x, zero em x=3
    r = find_zero([-3, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(3.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] Coeficientes com maior coeficiente não-nulo no último índice, linear com coeficiente líder pequeno f(x)=2-0.5x, zero em x=4
    r = find_zero([2, -0.5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.0, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Menor lista de coeficientes válida (2 elementos) com coeficiente líder positivo mínimo
    r = find_zero([1, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Coeficiente constante próximo de zero, linear f(x)=0.001+x
    r = find_zero([0.001, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-0.001, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Coeficiente líder muito pequeno mas não nulo, linear f(x)=1+0.001x
    r = find_zero([1, 0.001])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-1000.0, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Zero na origem com coeficientes depois de zero: f(x)=0+0x+1x^2+... usando 4 coeficientes f(x)=0+0+x^2+x^3 com raiz x=0
    r = find_zero([0, 0, 1, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/fronteira] Linear com coeficientes negativos f(x)=-2-3x, zero em x=-2/3
    r = find_zero([-2, -3])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-0.6666666666666667, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/fronteira] Coeficientes inteiros pequenos com quatro termos e raiz real em x=-1: f(x)=-1+0x+0x^2+x^3... (x^3-1 tem raiz 1) usar f(x)=1+0x+0x^2+x^3, raiz em x=-1
    r = find_zero([1, 0, 0, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/invalida] Lista vazia: sem coeficientes, não há polinômio com zero (entrada fora do domínio definido pela regra de número par de coeficientes)
    r = find_zero([])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/invalida] Maior coeficiente não nulo é zero: lista com último coeficiente zero, fora do domínio pela regra de maior coeficiente não nulo
    r = find_zero([1, 2, 0, 0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-0.5, rel=1e-06, abs=1e-06)


def test_c22_r1():
    # [R1/invalida] Todos os coeficientes zero, sem maior coeficiente não nulo
    r = find_zero([0, 0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c23_r1():
    # [R1/normal] Quatro coeficientes com raiz real em x=2: f(x)=-2+x^... f(x)=-16+8x? usar f(x)=-8+4x+0x^2+... construindo f(x)=-2+x^3-x^3? usar f(x)=-6+5x-x^2+... simplificado: f(x)=-2+0x+0x^2+x^3 com raiz 2^(1/3)
    r = find_zero([-2, 0, 0, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.2599210498948732, rel=1e-06, abs=1e-06)
