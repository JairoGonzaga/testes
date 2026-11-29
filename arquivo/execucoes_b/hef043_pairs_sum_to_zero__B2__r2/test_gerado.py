"""Testes gerados pela condição B2 (agente v2) para hef043_pairs_sum_to_zero."""

import math

import pytest

from alvo import pairs_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista do exemplo: nenhum par soma zero (1+3+5+0)
    assert pairs_sum_to_zero([1, 3, 5, 0]) == False


def test_c2_r1():
    # [R1/normal] Lista do exemplo com -2 e 1 não somando zero (1+(-2)=-1, 3+(-2)=1)
    assert pairs_sum_to_zero([1, 3, -2, 1]) == False


def test_c3_r1():
    # [R1/normal] Lista de positivos crescentes sem pares que somem zero
    assert pairs_sum_to_zero([1, 2, 3, 7]) == False


def test_c4_r1():
    # [R1/normal] Lista do exemplo com par 2 e -2? não; par 2 e -5? não; par -5 e 5 soma zero
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) == True


def test_c5_r1():
    # [R1/normal] Lista com um único elemento não forma par distinto
    assert pairs_sum_to_zero([1]) == False


def test_c6_r1():
    # [R1/normal] Par simples 1 e -1 que somam zero
    assert pairs_sum_to_zero([1, -1]) == True


def test_c7_r1():
    # [R1/normal] Par simples com negativo primeiro e positivo depois
    assert pairs_sum_to_zero([-3, 3]) == True


def test_c8_r1():
    # [R1/normal] Par que soma zero aparece no meio de uma lista maior
    assert pairs_sum_to_zero([10, 20, -7, 30, 7, 40]) == True


def test_c9_r1():
    # [R1/normal] Par que soma zero aparece no fim da lista
    assert pairs_sum_to_zero([9, 8, 6, -6]) == True


def test_c10_r1():
    # [R1/normal] Todos os elementos negativos, sem par que some zero
    assert pairs_sum_to_zero([-1, -2, -3, -4]) == False


def test_c11_r1():
    # [R1/normal] Todos os elementos positivos, sem par que some zero
    assert pairs_sum_to_zero([5, 10, 15, 20]) == False


def test_c12_r1():
    # [R1/normal] Lista com vários pares que somam zero
    assert pairs_sum_to_zero([4, -4, 8, -8]) == True


def test_c13_r1():
    # [R1/normal] Lista com números grandes em que um par soma zero
    assert pairs_sum_to_zero([1000000, 2, -1000000]) == True


def test_c14_r1():
    # [R1/normal] Lista com números grandes sem par que some zero
    assert pairs_sum_to_zero([1000000, 2, 1000001]) == False


def test_c15_r1():
    # [R1/fronteira] Lista vazia: não há dois elementos distintos
    assert pairs_sum_to_zero([]) == False


def test_c16_r1():
    # [R1/fronteira] Lista com dois elementos que somam zero (menor tamanho que pode dar True)
    assert pairs_sum_to_zero([0, 0]) == True


def test_c17_r1():
    # [R1/fronteira] Lista com dois elementos que não somam zero
    assert pairs_sum_to_zero([2, 3]) == False


def test_c18_r1():
    # [R1/fronteira] Zero isolado não forma par distinto com nenhum outro elemento
    assert pairs_sum_to_zero([0, 1, 2]) == False


def test_c19_r1():
    # [R1/fronteira] Elemento zero aparece uma vez e não forma par consigo mesmo
    assert pairs_sum_to_zero([0, 5, -3]) == False


def test_c20_r1():
    # [R1/fronteira] Par que soma zero com um valor de 1 e -1 sem outros elementos
    assert pairs_sum_to_zero([-1, 1, 7]) == True


def test_c21_r1():
    # [R1/fronteira] Dois zeros formam par distinto que soma zero
    assert pairs_sum_to_zero([3, 0, 0, 9]) == True


def test_c22_r1():
    # [R1/fronteira] Elemento repetido não positivo nem negativo sem par complementar (5 e 5 somam 10)
    assert pairs_sum_to_zero([5, 5]) == False


def test_c23_r1():
    # [R1/fronteira] Lista quase válida: soma próxima de zero mas não zero (1 e -2)
    assert pairs_sum_to_zero([1, -2]) == False


def test_c24_r1():
    # [R1/invalida] Entrada None no lugar da lista
    with pytest.raises(TypeError):
        pairs_sum_to_zero(None)


def test_c25_r1():
    # [R1/invalida] Entrada inteiro no lugar da lista
    with pytest.raises(TypeError):
        pairs_sum_to_zero(5)
