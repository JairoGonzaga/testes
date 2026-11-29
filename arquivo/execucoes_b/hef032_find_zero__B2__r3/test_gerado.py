"""Testes gerados pela condição B2 (agente v2) para hef032_find_zero."""

import math

import pytest

from alvo import find_zero


def test_c1_r1():
    # [R1/normal] Polinômio linear f(x)=1+2x; zero em x=-0.5 (exemplo da docstring)
    assert find_zero([1, 2]) == pytest.approx(-0.5)


def test_c2_r1():
    # [R1/normal] Cúbico (x-1)(x-2)(x-3); deve retornar um dos zeros (exemplo da docstring retorna 1.0)
    assert find_zero([-6, 11, -6, 1]) == pytest.approx(1.0)


def test_c3_r1():
    # [R1/normal] Linear f(x)=-4+2x; zero em x=2
    assert find_zero([-4, 2]) == pytest.approx(2.0)


def test_c4_r1():
    # [R1/normal] Linear f(x)=6-3x; zero em x=2
    assert find_zero([6, -3]) == pytest.approx(2.0)


def test_c5_r1():
    # [R1/normal] Linear f(x)=10+5x; zero em x=-2
    assert find_zero([10, 5]) == pytest.approx(-2.0)


def test_c6_r1():
    # [R1/normal] Linear f(x)=-1+4x; zero em x=0.25
    assert find_zero([-1, 4]) == pytest.approx(0.25)


def test_c7_r1():
    # [R1/normal] Quadrático f(x)=x^2-1 (coeficientes [-1,0,1]); zeros ±1; deve retornar um deles
    assert find_zero([-1, 0, 1]) == pytest.approx(1.0)


def test_c8_r1():
    # [R1/normal] Quadrático f(x)=(x-2)(x-4)=8-6x+x^2; retorna um dos zeros 2 ou 4 (verifica-se 2.0)
    assert find_zero([8, -6, 1]) == pytest.approx(2.0)


def test_c9_r1():
    # [R1/normal] Cúbico f(x)=(x+1)(x-1)(x-2)=2-x-2x^2+x^3 (coeficientes [2,-1,-2,1]); retorna o zero -1.0
    assert find_zero([2, -1, -2, 1]) == pytest.approx(-1.0)


def test_c10_r1():
    # [R1/normal] Linear com coeficiente líder não unitário f(x)=3+6x; zero em -0.5
    assert find_zero([3, 6]) == pytest.approx(-0.5)


def test_c11_r1():
    # [R1/normal] Linear com coeficientes fracionários f(x)=1.5+0.5x; zero em -3
    assert find_zero([1.5, 0.5]) == pytest.approx(-3.0)


def test_c12_r1():
    # [R1/normal] Linear com coeficiente constante negativo e líder positivo f(x)=-10+2x; zero em 5
    assert find_zero([-10, 2]) == pytest.approx(5.0)


def test_c13_r1():
    # [R1/normal] Linear com termo constante zero f(x)=0+7x; zero em 0
    assert find_zero([0, 7]) == pytest.approx(0.0)


def test_c14_r1():
    # [R1/normal] Quadrático f(x)=x^2-4x+3=(x-1)(x-3); retorna um dos zeros (1.0)
    assert find_zero([3, -4, 1]) == pytest.approx(1.0)


def test_c15_r1():
    # [R1/normal] Cúbico f(x)=(x-1)(x-2)(x-3) com coeficientes escalados por 2 (mesmas raízes)
    assert find_zero([-12, 22, -12, 2]) == pytest.approx(1.0)


def test_c16_r1():
    # [R1/fronteira] Lista de duas posições com coeficiente líder pequeno e constante grande; zero em x=-1000
    assert find_zero([1000, 1]) == pytest.approx(-1000.0)


def test_c17_r1():
    # [R1/fronteira] Linear com coeficiente líder 1 e constante 1; zero em -1
    assert find_zero([1, 1]) == pytest.approx(-1.0)


def test_c18_r1():
    # [R1/fronteira] Linear com coeficiente líder muito pequeno; zero em x=1e6 (f(x)=-1e6+1x)
    assert find_zero([-1000000, 1]) == pytest.approx(1000000.0)


def test_c19_r1():
    # [R1/fronteira] Lista com último coeficiente não nulo e zeros intermediários (x^3 - 1 => coeficientes [-1,0,0,1]); zero em 1
    assert find_zero([-1, 0, 0, 1]) == pytest.approx(1.0)


def test_c20_r1():
    # [R1/invalida] Lista com número ímpar de coeficientes (3 elementos) não é aceita pela função, conforme R1 (espera-se rejeição)
    with pytest.raises(ValueError):
        find_zero([1, 2, 3])


def test_c21_r1():
    # [R1/invalida] Lista de 1 elemento (número ímpar de coeficientes) é rejeitada conforme R1
    with pytest.raises(ValueError):
        find_zero([5])


def test_c22_r1():
    # [R1/invalida] Lista vazia (zero coeficientes, número par porém sem coeficiente líder não nulo) é rejeitada conforme R1
    with pytest.raises(ValueError):
        find_zero([])


def test_c23_r1():
    # [R1/invalida] Lista de 4 elementos cujo maior coeficiente não nulo está ausente (todos zeros) é rejeitada conforme R1
    with pytest.raises(ValueError):
        find_zero([0, 0, 0, 0])
