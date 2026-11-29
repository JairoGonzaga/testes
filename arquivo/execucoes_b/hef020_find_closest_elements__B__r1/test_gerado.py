"""Testes gerados pela condição B (agente) para hef020_find_closest_elements."""

import math

import pytest

from alvo import find_closest_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: o par mais próximo é (2.0, 2.2), retornado em ordem crescente
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == [2.0, 2.2]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com elementos repetidos: o par mais próximo é (2.0, 2.0) (distância zero)
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == [2.0, 2.0]


def test_c3_r1():
    # [R1/fronteira] Lista com exatamente dois elementos: deve retornar esses dois elementos em ordem crescente
    assert find_closest_elements([5.0, 1.0]) == [1.0, 5.0]


def test_c4_r1():
    # [R1/normal] Os dois elementos mais próximos estão no início e no fim da lista, independentemente da posição
    assert find_closest_elements([10.0, 50.0, 3.0, 99.0, 10.5]) == [10.0, 10.5]


def test_c5_r1():
    # [R1/normal] Números negativos e positivos: o par mais próximo é (-0.5, -0.4), ordenado como (menor, maior)
    assert find_closest_elements([-3.0, -0.5, 4.0, -0.4, 7.0]) == [-0.5, -0.4]


def test_c6_r1():
    # [R1/normal] Lista desordenada: a ordem da saída deve ser (menor, maior) mesmo quando o par aparece em ordem inversa na entrada
    assert find_closest_elements([9.0, 1.0, 7.0, 1.2, 4.0]) == [1.0, 1.2]


def test_c7_r1():
    # [R1/fronteira] Dois elementos iguais na lista: o par retornado deve ser (x, x)
    assert find_closest_elements([7.5, 2.0, 7.5]) == [7.5, 7.5]


def test_c8_r1():
    # [R1/invalida] Lista com menos de dois elementos (um único elemento) viola a precondição de comprimento mínimo
    with pytest.raises(ValueError):
        find_closest_elements([1.0])


def test_c9_r1():
    # [R1/invalida] Lista vazia viola a precondição de comprimento mínimo de dois elementos
    with pytest.raises(ValueError):
        find_closest_elements([])
