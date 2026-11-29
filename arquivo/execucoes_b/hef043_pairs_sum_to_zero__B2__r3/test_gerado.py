"""Testes gerados pela condição B2 (agente v2) para hef043_pairs_sum_to_zero."""

import math

import pytest

from alvo import pairs_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista do exemplo com zero isolado, sem par somando zero
    assert pairs_sum_to_zero([1, 3, 5, 0]) == False


def test_c2_r1():
    # [R1/normal] Lista com -2 e 1 mas sem par somando zero (1 aparece em posições distintas, mas -1 não existe)
    assert pairs_sum_to_zero([1, 3, -2, 1]) == False


def test_c3_r1():
    # [R1/normal] Lista somente com inteiros positivos crescentes, sem par nulo
    assert pairs_sum_to_zero([1, 2, 3, 7]) == False


def test_c4_r1():
    # [R1/normal] Lista do exemplo em que 2 e -2... ou 5 e -5 formam par somando zero
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) == True


def test_c5_r1():
    # [R1/normal] Lista com apenas um elemento: não há dois elementos distintos
    assert pairs_sum_to_zero([1]) == False


def test_c6_r1():
    # [R1/normal] Par simples 1 e -1 no início da lista
    assert pairs_sum_to_zero([1, -1]) == True


def test_c7_r1():
    # [R1/normal] Par simples -3 e 3 no fim da lista
    assert pairs_sum_to_zero([10, 20, 30, -3, 3]) == True


def test_c8_r1():
    # [R1/normal] Par de números grandes que somam zero
    assert pairs_sum_to_zero([1000000, -1000000]) == True


def test_c9_r1():
    # [R1/normal] Par de elementos negativos somados não dão zero (ambos negativos)
    assert pairs_sum_to_zero([-1, -2, -3]) == False


def test_c10_r1():
    # [R1/normal] Vários pares que somam zero (1/-1 e 2/-2)
    assert pairs_sum_to_zero([1, -1, 2, -2]) == True


def test_c11_r1():
    # [R1/normal] Par que soma zero aparece após vários elementos sem par
    assert pairs_sum_to_zero([5, 9, 14, 7, -7]) == True


def test_c12_r1():
    # [R1/normal] Lista com zeros repetidos: 0 + 0 soma zero mas são elementos distintos (posições distintas)
    assert pairs_sum_to_zero([0, 0]) == True


def test_c13_r1():
    # [R1/normal] Lista com um único zero não forma par consigo mesmo
    assert pairs_sum_to_zero([0]) == False


def test_c14_r1():
    # [R1/normal] Número sem par oposto na lista (-4 sem 4)
    assert pairs_sum_to_zero([4, -3, 8, -4]) == False


def test_c15_r1():
    # [R1/normal] Lista com valores repetidos sem oposto (2, 2, 2)
    assert pairs_sum_to_zero([2, 2, 2]) == False


def test_c16_r1():
    # [R1/normal] Par de opostos no meio de uma lista maior
    assert pairs_sum_to_zero([11, 22, -9, 33, 9, 44]) == True


def test_c17_r1():
    # [R1/fronteira] Lista vazia: não existem dois elementos distintos
    assert pairs_sum_to_zero([]) == False


def test_c18_r1():
    # [R1/fronteira] Duas posições com valor 1 e -1 mínimos após zero, limite do menor tamanho com par
    assert pairs_sum_to_zero([-1, 1]) == True


def test_c19_r1():
    # [R1/fronteira] Dois elementos que não somam zero (limite inferior de tamanho)
    assert pairs_sum_to_zero([1, 2]) == False


def test_c20_r1():
    # [R1/fronteira] Par com valor grande que ultrapassa 64 bits, soma zero
    assert pairs_sum_to_zero([10**30, -10**30]) == True


def test_c21_r1():
    # [R1/fronteira] Par grande que quase soma zero (diferença de 1), resultado False
    assert pairs_sum_to_zero([10**30, -(10**30) + 1]) == False


def test_c22_r1():
    # [R1/invalida] Argumento que não é lista: None não é um iterável de inteiros
    with pytest.raises(TypeError):
        pairs_sum_to_zero(None)
