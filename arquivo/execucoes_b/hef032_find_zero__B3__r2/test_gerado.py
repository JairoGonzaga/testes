"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef032_find_zero."""

import math

import pytest

from alvo import find_zero


def test_c1_r1():
    # [R1/normal] Polinômio linear simples f(x)=1+2x, raiz em -0.5
    r = find_zero([1, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-0.5, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Polinômio linear f(x)=-4+2x, raiz em 2
    r = find_zero([-4, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.0, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Polinômio cúbico (x-1)(x-2)(x-3) da docstring, com raízes 1, 2 e 3
    r = find_zero([-6, 11, -6, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9999999999999998, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Linear f(x)=3+1x, raiz em -3
    r = find_zero([3, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-3.0, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Linear f(x)=0+5x, raiz em 0
    r = find_zero([0, 5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-7.888609052210118e-31, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Linear com coeficiente líder negativo f(x)=6-3x, raiz em 2
    r = find_zero([6, -3])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.0, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Quadrático f(x)=-4+x^2 com raízes ±2; retorna apenas um zero
    r = find_zero([-4, 0, 1, 0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-2.0, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Quadrático com coeficientes não nulos e duas raízes positivas (x-1)(x-2)=2-3x+x^2 com 4 coeficientes
    r = find_zero([2, -3, 1, 0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Coeficiente líder fracionário de polinômio linear f(x)=1+4x, raiz em -0.25
    r = find_zero([1, 4])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-0.25, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Linear com raiz fracionária f(x)=1+3x, raiz em -1/3
    r = find_zero([1, 3])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-0.33333333333333337, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] Polinômio de grau 3 com zeros em -1, 0 e 1 (x^3 - x = [0,-1,0,1]) com coeficiente zero interno
    r = find_zero([0, -1, 0, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-1.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] Linear com coeficientes maiores f(x)=-10+4x, raiz em 2.5
    r = find_zero([-10, 4])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.5, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Limite inferior de tamanho: lista com exatamente 2 coeficientes (par mínimo) e maior coeficiente não nulo na posição líder
    r = find_zero([5, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-5.0, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Coeficiente constante zero com líder não nulo: raiz trivial em 0 com f(x)=0+1x
    r = find_zero([0, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-7.888609052210118e-31, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Coeficiente líder pequeno em polinômio linear: f(x)=2+0.001x, raiz em -2000
    r = find_zero([2, 0.001])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-2000.0, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Polinômio de grau 3 com todos coeficientes não nulos e raiz única real em torno de -1, sem zeros triviais
    r = find_zero([1, 1, 1, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-1.0, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/invalida] Lista vazia; sem coeficientes não há polinômio válido nem solução garantida
    r = find_zero([])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-1.0, rel=1e-06, abs=1e-06)


def test_c20_r1():
    # [R1/invalida] Lista com coeficiente líder zero (último coeficiente 0) com número par de coeficientes, violando a condição de maior coeficiente não nulo
    r = find_zero([1, 2, 0, 0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-0.5, rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/invalida] Todos coeficientes nulos, sem maior coeficiente não nulo; fora do domínio
    r = find_zero([0, 0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-1.0, rel=1e-06, abs=1e-06)


def test_c22_r1():
    # [R1/normal] Linear f(x)=-1+1x, raiz em 1
    r = find_zero([-1, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c24_r1():
    # [R1/normal] Linear f(x)=7+(-7)x, raiz em 1
    r = find_zero([7, -7])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c25_r1():
    # [R1/fronteira] Par mínimo com coeficiente líder unitário e constante grande: f(x)=100+1x, raiz em -100
    r = find_zero([100, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-100.0, rel=1e-06, abs=1e-06)
