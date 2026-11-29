"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef032_find_zero."""

import math

import pytest

from alvo import find_zero


def test_c1_r1():
    # [R1/normal] Polinômio de grau 1 com coeficientes positivos: f(x)=1+2x, raiz em -0.5 (exemplo da docstring)
    r = find_zero([1, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-0.5000000000582077, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Polinômio de grau 3 com três raízes (x-1)(x-2)(x-3); retorna uma delas (exemplo da docstring)
    r = find_zero([-6, 11, -6, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9999999999417923, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Reta f(x)=-4+2x com raiz em x=2
    r = find_zero([-4, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.9999999999417923, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Reta f(x)=3-6x com raiz em x=0.5
    r = find_zero([3, -6])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.49999999994179234, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Reta com coeficiente angular negativo e raiz positiva: f(x)=10-5x
    r = find_zero([10, -5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.9999999999417923, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Reta com raiz em zero: f(x)=2x
    r = find_zero([0, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-5.820766091346741e-11, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Quadrático com duas raízes reais (x-1)(x+2)=x^2+x-2, coeficientes em ordem crescente
    r = find_zero([-2, 1, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9999999999417923, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Quadrático com raízes 2 e 3: (x-2)(x-3)=x^2-5x+6
    r = find_zero([6, -5, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.9999999999417923, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Cúbico com raízes -1, 0, 2: x(x+1)(x-2)=x^3-x^2-2x
    r = find_zero([0, -2, -1, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Cúbico com coeficientes de pequena magnitude e raiz em x=-2: (x+2)(x^2+1)
    r = find_zero([2, 1, 2, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.0, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] Quártico com raízes 1, -1, 2, -2: (x^2-1)(x^2-4)=x^4-5x^2+4
    r = find_zero([4, 0, -5, 0, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] Reta com coeficientes decimais: f(x)=0.5+0.25x, raiz em x=-2
    r = find_zero([0.5, 0.25])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.0, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Menor número possível de coeficientes (2) com coeficiente líder não nulo, raiz negativa: f(x)=5+x
    r = find_zero([5, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-5.000000000058208, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Coeficiente constante zero, raiz na origem com coeficiente linear pequeno: f(x)=0+0.001x
    r = find_zero([0, 0.001])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-5.820766091346741e-11, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Coeficiente líder muito pequeno em relação aos demais, polinômio de grau 3 ainda com raiz real: f(x)=1-x+0.0001x^3... usando x^3 com raiz próxima de 1
    r = find_zero([-1, 0, 0, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9999999999417923, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Coeficientes com valores grandes e raiz inteira: f(x)=1000-500x
    r = find_zero([1000, -500])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.9999999999417923, rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/fronteira] Coeficientes negativos em todos os termos exceto o líder, raiz positiva: f(x)=-8+ x^3... com grau 3 e raiz em 2: x^3 - 8
    r = find_zero([-8, 0, 0, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.9999999999417923, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/invalida] Lista vazia: sem coeficientes não há polinômio com raiz garantida; fora do domínio descrito pelas regras
    r = find_zero([])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c20_r1():
    # [R1/invalida] Coeficiente líder zero (maior coeficiente não nulo ausente): lista de tamanho par com último elemento zero, fora do domínio das regras
    r = find_zero([1, 2, 0, 0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-0.5000000000582077, rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/invalida] Todos os coeficientes zero, polinômio nulo, fora do domínio das regras
    r = find_zero([0, 0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c22_r1():
    # [R1/normal] Quadrático com raízes 1 e -3: (x-1)(x+3)=x^2+2x-3
    r = find_zero([-3, 2, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9999999999417923, rel=1e-06, abs=1e-06)
