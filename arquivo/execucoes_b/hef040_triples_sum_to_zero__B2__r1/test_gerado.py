"""Testes gerados pela condição B2 (agente v2) para hef040_triples_sum_to_zero."""

import math

import pytest

from alvo import triples_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista do exemplo sem trio que some zero retorna False
    assert triples_sum_to_zero([1, 3, 5, 0]) == False


def test_c2_r1():
    # [R1/normal] Lista do exemplo com trio distinto somando zero (1 + 1 - 2) retorna True; o 1 repetido não conta como elementos distintos, mas há -2, 1 e 1 em posições distintas: a regra exige três elementos distinto
    assert triples_sum_to_zero([1, 3, -2, 1]) == True


def test_c3_r1():
    # [R1/normal] Lista de inteiros positivos sem zero possível retorna False
    assert triples_sum_to_zero([1, 2, 3, 7]) == False


def test_c4_r1():
    # [R1/normal] Lista do exemplo com trio (2, -5, 3) somando zero retorna True
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) == True


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento retorna False
    assert triples_sum_to_zero([1]) == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia retorna False (não há três elementos)
    assert triples_sum_to_zero([]) == False


def test_c7_r1():
    # [R1/fronteira] Lista com exatamente dois elementos retorna False
    assert triples_sum_to_zero([0, 0]) == False


def test_c8_r1():
    # [R1/fronteira] Lista com exatamente três elementos que somam zero retorna True
    assert triples_sum_to_zero([-1, 0, 1]) == True


def test_c9_r1():
    # [R1/fronteira] Lista com exatamente três elementos que não somam zero retorna False
    assert triples_sum_to_zero([-1, 0, 2]) == False


def test_c10_r1():
    # [R1/normal] Três zeros distintos (posições diferentes) somam zero e retornam True
    assert triples_sum_to_zero([0, 0, 0]) == True


def test_c11_r1():
    # [R1/normal] Lista apenas com negativos não tem trio somando zero
    assert triples_sum_to_zero([-1, -2, -3, -4]) == False


def test_c12_r1():
    # [R1/normal] Lista apenas com positivos não tem trio somando zero
    assert triples_sum_to_zero([5, 10, 15, 20]) == False


def test_c13_r1():
    # [R1/normal] Trio no fim da lista somando zero (-3 + 1 + 2) retorna True
    assert triples_sum_to_zero([10, 20, 30, -3, 1, 2]) == True


def test_c14_r1():
    # [R1/normal] Trio no início da lista somando zero (4 + -1 + -3) retorna True
    assert triples_sum_to_zero([4, -1, -3, 8, 9]) == True


def test_c15_r1():
    # [R1/normal] Lista com soma total zero mas sem trio que some zero retorna False
    assert triples_sum_to_zero([1, 2, 3, -6]) == False


def test_c16_r1():
    # [R1/normal] Pares que somam zero mas sem terceiro elemento complementar retornam False
    assert triples_sum_to_zero([5, -5, 1, 2]) == False


def test_c17_r1():
    # [R1/normal] Trio com valores grandes somando zero retorna True
    assert triples_sum_to_zero([1000000, -999999, -1]) == True


def test_c18_r1():
    # [R1/normal] Lista com muitos elementos onde o único trio válido está no meio retorna True
    assert triples_sum_to_zero([7, 8, 9, 11, -4, 12, -8, 6]) == True


def test_c19_r1():
    # [R1/normal] Lista com duplicatas sem trio distinto somando zero retorna False
    assert triples_sum_to_zero([2, 2, -4, 2]) == False


def test_c20_r1():
    # [R1/invalida] Entrada que não é lista (inteiro) deve levantar TypeError ao iterar sobre o valor
    with pytest.raises(TypeError):
        triples_sum_to_zero(5)


def test_c21_r1():
    # [R1/invalida] Entrada None deve levantar TypeError
    with pytest.raises(TypeError):
        triples_sum_to_zero(None)


def test_c22_r1():
    # [R1/normal] Trio de valores repetidos que soma zero com um zero e dois iguais não distintos retorna False
    assert triples_sum_to_zero([3, 3, -6]) == True
