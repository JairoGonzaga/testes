"""Testes gerados pela condição B2 (agente v2) para hef040_triples_sum_to_zero."""

import math

import pytest

from alvo import triples_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista do exemplo 1 sem trio que soma zero
    assert triples_sum_to_zero([1, 3, 5, 0]) == False


def test_c2_r1():
    # [R1/normal] Trio [1, 3, -2] soma zero com elementos distintos
    assert triples_sum_to_zero([1, 3, -2, 1]) == True


def test_c3_r1():
    # [R1/normal] Lista de inteiros positivos sem trio que soma zero
    assert triples_sum_to_zero([1, 2, 3, 7]) == False


def test_c4_r1():
    # [R1/normal] Trio [2, -5, 3] soma zero dentro de lista maior
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) == True


def test_c5_r1():
    # [R1/fronteira] Lista com apenas um elemento não possui trio
    assert triples_sum_to_zero([1]) == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia não possui trio
    assert triples_sum_to_zero([]) == False


def test_c7_r1():
    # [R1/fronteira] Lista com dois elementos não possui trio, mesmo que somem zero
    assert triples_sum_to_zero([1, -1]) == False


def test_c8_r1():
    # [R1/fronteira] Exatamente três elementos que somam zero
    assert triples_sum_to_zero([1, 2, -3]) == True


def test_c9_r1():
    # [R1/fronteira] Exatamente três elementos que não somam zero
    assert triples_sum_to_zero([1, 2, 3]) == False


def test_c10_r1():
    # [R1/normal] Trio composto apenas por zeros, elementos distintos em posição
    assert triples_sum_to_zero([0, 0, 0]) == True


def test_c11_r1():
    # [R1/fronteira] Dois zeros e um não zero: soma não é zero
    assert triples_sum_to_zero([0, 0, 1]) == False


def test_c12_r1():
    # [R1/normal] Somente negativos, nenhum trio soma zero
    assert triples_sum_to_zero([-1, -2, -3, -4]) == False


def test_c13_r1():
    # [R1/normal] Somente negativos com trio que soma zero impossível (sem positivos)
    assert triples_sum_to_zero([-5, -6, -7, -8, -9]) == False


def test_c14_r1():
    # [R1/normal] Trio [-4, 1, 3] em lista com negativos e positivos
    assert triples_sum_to_zero([-4, 8, 1, 9, 3]) == True


def test_c15_r1():
    # [R1/fronteira] Soma zero só ocorre com um mesmo elemento repetido em 3 posições distintas da lista
    assert triples_sum_to_zero([2, 2, 2, 5]) == False


def test_c16_r1():
    # [R1/normal] Trio que soma zero aparece no final da lista
    assert triples_sum_to_zero([10, 20, 30, 40, -5, -25]) == True


def test_c17_r1():
    # [R1/normal] Trio que soma zero aparece no início da lista
    assert triples_sum_to_zero([-10, 4, 6, 100, 200]) == True


def test_c18_r1():
    # [R1/normal] Lista longa sem nenhum trio que soma zero
    assert triples_sum_to_zero([1, 2, 4, 8, 16, 32, 64]) == False


def test_c19_r1():
    # [R1/normal] Pares que somam zero, mas sem terceiro elemento que complete trio
    assert triples_sum_to_zero([3, -3, 7, -7]) == False


def test_c20_r1():
    # [R1/normal] Trio que soma zero com números grandes
    assert triples_sum_to_zero([1000000, -1500000, 500000, 42]) == True


def test_c21_r1():
    # [R1/normal] Lista com repetições sem trio de elementos distintos que some zero
    assert triples_sum_to_zero([5, 5, -10, 5]) == True


def test_c22_r1():
    # [R1/invalida] Argumento que não é lista (inteiro) deve gerar erro de tipo
    with pytest.raises(TypeError):
        triples_sum_to_zero(5)
