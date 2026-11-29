"""Testes gerados pela condição B2 (agente v2) para hef020_find_closest_elements."""

import math

import pytest

from alvo import find_closest_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: par mais próximo é (2.0, 2.2) em lista com elementos variados
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com valores repetidos: par mais próximo é (2.0, 2.0) (distância zero)
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


def test_c3_r1():
    # [R1/normal] Lista de exatamente dois elementos: devolve ambos em ordem crescente
    assert find_closest_elements([1.0, 2.0]) == (1.0, 2.0)


def test_c4_r1():
    # [R1/normal] Lista de dois elementos fora de ordem: a saída deve ser (menor, maior)
    assert find_closest_elements([5.0, 1.0]) == (1.0, 5.0)


def test_c5_r1():
    # [R1/normal] Par mais próximo está no final da lista, não no início
    assert find_closest_elements([10.0, 0.0, 50.0, 49.5]) == (49.5, 50.0)


def test_c6_r1():
    # [R1/normal] Par mais próximo está no início da lista
    assert find_closest_elements([1.0, 1.1, 9.0, 20.0]) == (1.0, 1.1)


def test_c7_r1():
    # [R1/normal] Par mais próximo no meio da lista, com números negativos
    assert find_closest_elements([-10.0, -3.0, 7.0, -2.5, 15.0]) == (-3.0, -2.5)


def test_c8_r1():
    # [R1/normal] Par mais próximo atravessa zero (um negativo e um positivo)
    assert find_closest_elements([-0.4, 3.0, 0.3, 8.0]) == (-0.4, 0.3)


def test_c9_r1():
    # [R1/normal] Números decimais pequenos com diferença mínima clara
    assert find_closest_elements([0.001, 0.5, 0.0035, 0.9]) == (0.001, 0.0035)


def test_c10_r1():
    # [R1/normal] Lista com todos os elementos iguais: qualquer par tem distância zero, devolve (x, x)
    assert find_closest_elements([4.0, 4.0, 4.0]) == (4.0, 4.0)


def test_c11_r1():
    # [R1/normal] Lista desordenada com inteiros em float: par mais próximo é (100.0, 101.0)
    assert find_closest_elements([100.0, 200.0, 300.0, 101.0, 400.0]) == (100.0, 101.0)


def test_c12_r1():
    # [R1/normal] Ordem de entrada invertida no par vencedor deve ser normalizada para (menor, maior)
    assert find_closest_elements([9.0, 2.2, 2.0, 7.0]) == (2.0, 2.2)


def test_c13_r1():
    # [R1/fronteira] Limite inferior: lista com exatamente dois elementos iguais
    assert find_closest_elements([3.0, 3.0]) == (3.0, 3.0)


def test_c14_r1():
    # [R1/fronteira] Limite inferior: lista com exatamente dois elementos negativos
    assert find_closest_elements([-8.0, -2.0]) == (-8.0, -2.0)


def test_c15_r1():
    # [R1/fronteira] Diferença mínima entre pares competidores: o par com menor distância (0.01) vence um par de distância 0.02
    assert find_closest_elements([1.0, 1.02, 5.0, 5.01]) == (5.0, 5.01)


def test_c16_r1():
    # [R1/fronteira] Entrada com valores grandes e distância pequena entre eles
    assert find_closest_elements([1000000.0, 3000000.0, 1000000.5]) == (1000000.0, 1000000.5)


def test_c17_r1():
    # [R1/normal] Lista com muitos elementos: par mais próximo está entre os extremos
    assert find_closest_elements([0.0, 10.0, 20.0, 30.0, 40.0, 50.0, 60.0, 33.3, 70.0, 80.0]) == (30.0, 33.3)


def test_c18_r1():
    # [R1/normal] Lista de dois elementos com valores decimais de sinais opostos
    assert find_closest_elements([-1.5, 1.5]) == (-1.5, 1.5)


def test_c19_r1():
    # [R1/normal] Par vencedor é o de menor distância mesmo com um par de valores idênticos mais adiante
    assert find_closest_elements([2.0, 9.0, 5.0, 5.0, 1.0]) == (5.0, 5.0)


def test_c20_r1():
    # [R1/invalida] Lista vazia viola a pré-condição de comprimento mínimo dois
    with pytest.raises(ValueError):
        find_closest_elements([])


def test_c21_r1():
    # [R1/invalida] Lista com um único elemento viola a pré-condição de comprimento mínimo dois
    with pytest.raises(ValueError):
        find_closest_elements([7.0])
