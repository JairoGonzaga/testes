"""Testes gerados pela condição B2 (agente v2) para hef043_pairs_sum_to_zero."""

import math

import pytest

from alvo import pairs_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista do exemplo com zero isolado, sem par somando zero
    assert pairs_sum_to_zero([1, 3, 5, 0]) == False


def test_c2_r1():
    # [R1/normal] Duas ocorrências de 1 e um -2: nenhum par distinto soma zero
    assert pairs_sum_to_zero([1, 3, -2, 1]) == False


def test_c3_r1():
    # [R1/normal] Somente valores positivos crescentes, nenhum par soma zero
    assert pairs_sum_to_zero([1, 2, 3, 7]) == False


def test_c4_r1():
    # [R1/normal] Par 2 e -2 presente, soma zero entre elementos distintos
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) == True


def test_c5_r1():
    # [R1/normal] Lista com um único elemento não forma par distinto
    assert pairs_sum_to_zero([1]) == False


def test_c6_r1():
    # [R1/normal] Par simples 3 e -3 no meio da lista
    assert pairs_sum_to_zero([3, -3]) == True


def test_c7_r1():
    # [R1/normal] Par no início da lista com negativo primeiro
    assert pairs_sum_to_zero([-7, 1, 2, 7]) == True


def test_c8_r1():
    # [R1/normal] Par no fim da lista após vários elementos não pareáveis
    assert pairs_sum_to_zero([10, 20, 30, 40, -40]) == True


def test_c9_r1():
    # [R1/normal] Vários pares que somam zero em posições diferentes
    assert pairs_sum_to_zero([1, -1, 2, -2, 3, -3]) == True


def test_c10_r1():
    # [R1/normal] Apenas números negativos, sem par somando zero
    assert pairs_sum_to_zero([-1, -2, -3, -4]) == False


def test_c11_r1():
    # [R1/normal] Números grandes com par simétrico presente
    assert pairs_sum_to_zero([1000000, 5, -1000000]) == True


def test_c12_r1():
    # [R1/normal] Números grandes sem par simétrico
    assert pairs_sum_to_zero([1000000, 5, -999999]) == False


def test_c13_r1():
    # [R1/fronteira] Lista vazia: não há dois elementos distintos
    assert pairs_sum_to_zero([]) == False


def test_c14_r1():
    # [R1/fronteira] Duas posições com 0 e 0: são elementos distintos e somam zero
    assert pairs_sum_to_zero([0, 0]) == True


def test_c15_r1():
    # [R1/fronteira] Um único zero não forma par distinto
    assert pairs_sum_to_zero([0]) == False


def test_c16_r1():
    # [R1/fronteira] Zero repetido três vezes: há pares distintos de zeros
    assert pairs_sum_to_zero([0, 5, 0, 0]) == True


def test_c17_r1():
    # [R1/fronteira] Um elemento igual a zero e os demais não-nulos sem simétrico
    assert pairs_sum_to_zero([0, 1, 2]) == False


def test_c18_r1():
    # [R1/fronteira] Um elemento único não pode formar par consigo mesmo (1 não soma zero com ele mesmo)
    assert pairs_sum_to_zero([1, 2, 4]) == False


def test_c19_r1():
    # [R1/fronteira] Valor isolado 0 combinado com outros sem par: par distinto precisa existir
    assert pairs_sum_to_zero([0, 3, -4, 7]) == False


def test_c20_r1():
    # [R1/fronteira] Par 1 e -1 exatamente nas duas primeiras posições
    assert pairs_sum_to_zero([1, -1]) == True


def test_c21_r1():
    # [R1/fronteira] Lista de dois elementos que quase somam zero (diferença de 1)
    assert pairs_sum_to_zero([2, -1]) == False


def test_c22_r1():
    # [R1/invalida] Entrada não é lista: a função aceita apenas lista de inteiros
    with pytest.raises(TypeError):
        pairs_sum_to_zero(None)
