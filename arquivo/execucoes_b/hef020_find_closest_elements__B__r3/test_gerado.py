"""Testes gerados pela condição B (agente) para hef020_find_closest_elements."""

import math

import pytest

from alvo import find_closest_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: o par mais próximo é (2.0, 2.2), retornado em ordem crescente
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == [2.0, 2.2]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: elementos repetidos formam o par mais próximo (distância zero), retornado como (2.0, 2.0)
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == [2.0, 2.0]


def test_c3_r1():
    # [R1/normal] Ordem de entrada invertida: o menor número deve vir primeiro no retorno, independentemente da posição na lista
    assert find_closest_elements([5.0, 1.0, 9.0, 2.2, 2.0]) == [2.0, 2.2]


def test_c4_r1():
    # [R1/normal] Par mais próximo localizado no final da lista; retorno deve estar em ordem (menor, maior)
    assert find_closest_elements([10.0, 20.0, 30.0, 7.5, 7.7]) == [7.5, 7.7]


def test_c5_r1():
    # [R1/fronteira] Lista com exatamente dois elementos: deve retornar esses dois elementos em ordem crescente
    assert find_closest_elements([3.0, 1.0]) == [1.0, 3.0]


def test_c6_r1():
    # [R1/fronteira] Lista com exatamente dois elementos iguais: retorna o par (x, x)
    assert find_closest_elements([4.0, 4.0]) == [4.0, 4.0]


def test_c7_r1():
    # [R1/normal] Números negativos e positivos misturados: o par mais próximo é identificado corretamente
    assert find_closest_elements([-10.0, -3.0, 0.5, -2.9, 8.0]) == [-3.0, -2.9]
