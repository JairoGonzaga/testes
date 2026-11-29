"""Testes gerados pela condição B (agente) para hef020_find_closest_elements."""

import math

import pytest

from alvo import find_closest_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: o par mais próximo é (2.0, 2.2), retornado em ordem (menor, maior)
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == [2.0, 2.2]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com valores repetidos: par de elementos iguais (2.0, 2.0) é o mais próximo (distância zero)
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == [2.0, 2.0]


def test_c3_r1():
    # [R1/normal] Lista com exatamente dois elementos: deve retornar esses dois elementos ordenados (menor, maior)
    assert find_closest_elements([5.0, 1.0]) == [1.0, 5.0]


def test_c4_r1():
    # [R1/normal] O menor e o maior elementos da lista são o par mais próximo: deve ser retornado em ordem crescente, independentemente da posição na entrada
    assert find_closest_elements([10.0, 0.5, 3.0, 7.0, 0.7]) == [0.5, 0.7]


def test_c5_r1():
    # [R1/normal] Números negativos e positivos: o par mais próximo deve ser identificado corretamente
    assert find_closest_elements([-10.0, -3.0, 4.0, -2.9, 8.0]) == [-3.0, -2.9]


def test_c6_r1():
    # [R1/fronteira] Lista de tamanho mínimo com dois elementos iguais: retorna o par (x, x)
    assert find_closest_elements([3.0, 3.0]) == [3.0, 3.0]


def test_c7_r1():
    # [R1/fronteira] Par mais próximo formado por elementos em posições extremas (primeiro e último) da lista, em ordem invertida na entrada
    assert find_closest_elements([2.5, 100.0, -50.0, 2.6]) == [2.5, 2.6]


def test_c8_r1():
    # [R1/normal] Valores fracionários muito próximos entre si: o par com menor diferença é identificado
    assert find_closest_elements([0.1, 0.30001, 0.3, 0.9]) == [0.3, 0.30001]


def test_c9_r1():
    # [R1/invalida] Lista com menos de dois elementos (vazia) está fora do domínio definido pela regra (comprimento mínimo de dois)
    with pytest.raises(ValueError):
        find_closest_elements([])


def test_c10_r1():
    # [R1/invalida] Lista com apenas um elemento está fora do domínio definido pela regra (comprimento mínimo de dois)
    with pytest.raises(ValueError):
        find_closest_elements([1.0])
