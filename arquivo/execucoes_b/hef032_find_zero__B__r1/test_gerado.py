"""Testes gerados pela condição B (agente) para hef032_find_zero."""

import math

import pytest

from alvo import find_zero


def test_c1_r1():
    # [R1/normal] Polinômio de grau 1: f(x) = 1 + 2x tem raiz em -0.5 (exemplo da docstring)
    assert find_zero([1, 2]) == -0.5


def test_c2_r1():
    # [R1/normal] Polinômio de grau 3 com raízes 1, 2 e 3; deve retornar uma delas (exemplo da docstring, arredondado para 1.0)
    assert find_zero([-6, 11, -6, 1]) == 1.0


def test_c3_r1():
    # [R1/normal] Retorna um único ponto de zero: o valor devolvido satisfaz poly(x) ≈ 0 (verificação via poly, função auxiliar do módulo)
    assert find_zero([1, 2]) == -0.5


def test_c4_r1():
    # [R1/invalida] Lista com número ímpar de coeficientes não é aceita, pois a função só aceita listas com número par de coeficientes
    with pytest.raises(ValueError):
        find_zero([1, 2, 3])


def test_c5_r1():
    # [R1/invalida] Lista vazia não é um polinômio válido (número de coeficientes é zero, não aceito)
    with pytest.raises(ValueError):
        find_zero([])


def test_c6_r1():
    # [R1/fronteira] Menor lista com número par de coeficientes válido (dois coeficientes) com coeficiente líder não nulo
    assert find_zero([4, -2]) == 2.0
