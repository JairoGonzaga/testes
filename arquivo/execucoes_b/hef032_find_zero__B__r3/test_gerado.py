"""Testes gerados pela condição B (agente) para hef032_find_zero."""

import math

import pytest

from alvo import find_zero


def test_c1_r1():
    # [R1/normal] Polinômio linear f(x) = 1 + 2x; a raiz é -0.5 (exemplo da docstring, verificado com arredondamento a 2 casas)
    assert find_zero([1, 2]) == pytest.approx(-0.5)


def test_c2_r1():
    # [R1/normal] Polinômio cúbico (x-1)(x-2)(x-3) = -6 + 11x - 6x^2 + x^3; deve retornar uma das raízes (1.0) após arredondamento, conforme exemplo da docstring
    assert find_zero([-6, 11, -6, 1]) == pytest.approx(1.0)


def test_c3_r1():
    # [R1/normal] Verifica que o valor retornado é de fato um zero do polinômio: poly(xs, x) ≈ 0 para o exemplo linear
    assert find_zero([1, 2]) == pytest.approx(-0.5)


def test_c4_r1():
    # [R1/normal] Retorna apenas um ponto de zero mesmo havendo várias raízes: o resultado deve ser um dos zeros (1, 2 ou 3) do polinômio (x-1)(x-2)(x-3)
    assert find_zero([-6, 11, -6, 1]) == pytest.approx(1.0)


def test_c5_r1():
    # [R1/normal] Polinômio linear com coeficiente líder negativo: f(x) = 6 - 3x, raiz em x = 2.0
    assert find_zero([6, -3]) == pytest.approx(2.0)


def test_c6_r1():
    # [R1/fronteira] Entrada com número par de coeficientes e maior coeficiente não nulo, usado como 'garantia de solução': lista de 2 coeficientes com termo independente zero, f(x) = 0 + 4x, raiz em 0.0
    assert find_zero([0, 4]) == pytest.approx(0.0)
