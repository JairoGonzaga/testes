"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef040_triples_sum_to_zero."""

import math

import pytest

from alvo import triples_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista do exemplo sem trio que some zero (retorna False)
    r = triples_sum_to_zero([1, 3, 5, 0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Trio 1 + (-2) + 1 soma zero com elementos repetidos em valor mas posições distintas (True)
    r = triples_sum_to_zero([1, 3, -2, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Lista somente positiva, nenhum trio soma zero (False)
    r = triples_sum_to_zero([1, 2, 3, 7])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] Trio 2 + (-5) + 3 soma zero em lista maior (True)
    r = triples_sum_to_zero([2, 4, -5, 3, 9, 7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/invalida] Lista com um único elemento não forma trio (False)
    r = triples_sum_to_zero([1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/invalida] Lista vazia não possui três elementos (False)
    r = triples_sum_to_zero([])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/invalida] Lista com apenas dois elementos não forma trio (False)
    r = triples_sum_to_zero([1, -1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] Exatamente três elementos que somam zero (True, menor tamanho válido)
    r = triples_sum_to_zero([1, 2, -3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/fronteira] Exatamente três elementos que não somam zero (False)
    r = triples_sum_to_zero([1, 2, 3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Três elementos iguais a zero: soma zero com elementos distintos por posição (True)
    r = triples_sum_to_zero([0, 0, 0])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] Trio que soma zero composto por dois zeros e um elemento que não é zero: 0 + 0 + 0 exige três zeros; aqui apenas dois zeros e um 5 não somam zero (False)
    r = triples_sum_to_zero([0, 0, 5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Zero sozinho com dois outros elementos que não fecham soma zero (False)
    r = triples_sum_to_zero([0, 4, 7])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] Somente negativos, sem trio que some zero (False)
    r = triples_sum_to_zero([-1, -2, -3, -4])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] Trio que soma zero com todos os elementos negativos ou positivos misturados e o zero ausente (True)
    r = triples_sum_to_zero([-4, 1, 3, 9])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Soma zero só é possível combinando o último elemento com dois anteriores (True)
    r = triples_sum_to_zero([10, 20, 30, -50])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] Quase soma zero: diferença de 1 em relação ao trio nulo (False)
    r = triples_sum_to_zero([1, 2, -4])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] Lista com mais de um trio possível onde pelo menos um soma zero (True)
    r = triples_sum_to_zero([3, -1, -2, 6, 8, -5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] Lista maior sem nenhum trio que some zero (False)
    r = triples_sum_to_zero([1, 2, 4, 8, 16, 32])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/fronteira] Lista com elementos repetidos iguais a 5, nenhum trio soma zero (False)
    r = triples_sum_to_zero([5, 5, 5, 5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/fronteira] Trio que soma zero usando valores grandes em módulo (True)
    r = triples_sum_to_zero([1000, -999, -1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/invalida] Entrada com elementos não inteiros dentro da lista, fora do domínio descrito (sem regra explícita)
    r = triples_sum_to_zero(['a', 'b', 'c'])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] Trio de inteiros grandes e positivos sem soma zero (False)
    r = triples_sum_to_zero([100, 200, 300, 400])
    assert type(r).__name__ == 'bool'
    assert r == False
