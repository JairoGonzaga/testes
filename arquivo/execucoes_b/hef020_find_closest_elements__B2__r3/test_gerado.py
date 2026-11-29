"""Testes gerados pela condição B2 (agente v2) para hef020_find_closest_elements."""

import math

import pytest

from alvo import find_closest_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: par mais próximo é (2.0, 2.2) em lista com elementos distintos
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: valores repetidos produzem par de elementos iguais (2.0, 2.0)
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


def test_c3_r1():
    # [R1/normal] Lista de exatamente dois elementos: devolve ambos em ordem crescente
    assert find_closest_elements([5.0, 1.0]) == (1.0, 5.0)


def test_c4_r1():
    # [R1/normal] Lista de exatamente dois elementos já em ordem crescente
    assert find_closest_elements([1.0, 5.0]) == (1.0, 5.0)


def test_c5_r1():
    # [R1/normal] O par mais próximo está no início da lista
    assert find_closest_elements([1.0, 1.1, 10.0, 20.0]) == (1.0, 1.1)


def test_c6_r1():
    # [R1/normal] O par mais próximo está no fim da lista
    assert find_closest_elements([10.0, 20.0, 30.0, 40.0, 40.5]) == (40.0, 40.5)


def test_c7_r1():
    # [R1/normal] O par mais próximo está no meio da lista
    assert find_closest_elements([1.0, 50.0, 100.0, 103.0, 200.0]) == (100.0, 103.0)


def test_c8_r1():
    # [R1/normal] Números negativos: par mais próximo entre negativos
    assert find_closest_elements([-10.0, -3.0, -2.9, 5.0]) == (-3.0, -2.9)


def test_c9_r1():
    # [R1/normal] Par mais próximo cruza zero: um negativo e um positivo
    assert find_closest_elements([-0.1, 0.05, 3.0, 8.0]) == (-0.1, 0.05)


def test_c10_r1():
    # [R1/normal] Ordem de saída é sempre (menor, maior), mesmo quando o par mais próximo aparece com o maior primeiro na entrada
    assert find_closest_elements([9.0, 2.0, 7.0, 2.5]) == (2.0, 2.5)


def test_c11_r1():
    # [R1/normal] Números decimais pequenos com diferença mínima clara
    assert find_closest_elements([0.001, 0.5, 0.9, 0.9005]) == (0.9, 0.9005)


def test_c12_r1():
    # [R1/normal] Inteiros passados como float representam a mesma regra
    assert find_closest_elements([4.0, 9.0, 1.0, 3.0]) == (3.0, 4.0)


def test_c13_r1():
    # [R1/fronteira] Lista de comprimento mínimo (2) com elementos iguais
    assert find_closest_elements([7.0, 7.0]) == (7.0, 7.0)


def test_c14_r1():
    # [R1/fronteira] Lista de comprimento mínimo (2) com elementos negativos distintos
    assert find_closest_elements([-2.0, -8.0]) == (-8.0, -2.0)


def test_c15_r1():
    # [R1/fronteira] Três ou mais valores iguais: par de iguais é o mais próximo (diferença zero)
    assert find_closest_elements([3.0, 3.0, 3.0, 9.0]) == (3.0, 3.0)


def test_c16_r1():
    # [R1/fronteira] Vários pares com a mesma diferença mínima: deve devolver um par de distância mínima com ordem correta
    assert find_closest_elements([1.0, 2.0, 3.0]) == (1.0, 2.0)


def test_c17_r1():
    # [R1/fronteira] Duas ocorrências do mesmo valor mais próximas que qualquer outro par, em posições distantes
    assert find_closest_elements([1.0, 100.0, 50.0, 1.0, 75.0]) == (1.0, 1.0)


def test_c18_r1():
    # [R1/fronteira] Magnitudes muito grandes, diferença mínima ainda bem definida
    assert find_closest_elements([1e12, 5e12, 1e12 + 1.0]) == (1e12, 1e12 + 1.0)


def test_c19_r1():
    # [R1/invalida] Lista vazia viola a pré-condição de comprimento mínimo dois
    with pytest.raises(ValueError):
        find_closest_elements([])


def test_c20_r1():
    # [R1/invalida] Lista com um único elemento viola a pré-condição de comprimento mínimo dois
    with pytest.raises(ValueError):
        find_closest_elements([4.2])
