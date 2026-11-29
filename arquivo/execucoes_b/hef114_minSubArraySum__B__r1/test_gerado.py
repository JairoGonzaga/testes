"""Testes gerados pela condição B (agente) para hef114_minSubArraySum."""

import math

import pytest

from alvo import minSubArraySum


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: a menor soma de sub-array em lista com valores positivos e negativos mistos deve ser 1 (sub-array [1])
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos negativos; a menor soma é a soma de todos eles (-6)
    assert minSubArraySum([-1, -2, -3]) == -6


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento positivo; o único sub-array não vazio é o próprio elemento
    assert minSubArraySum([5]) == 5


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento negativo; o único sub-array não vazio é o próprio elemento
    assert minSubArraySum([-7]) == -7


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento zero
    assert minSubArraySum([0]) == 0


def test_c6_r1():
    # [R1/normal] Todos os elementos positivos; a menor soma é o menor elemento isolado (sub-array de tamanho 1)
    assert minSubArraySum([3, 1, 4, 2]) == 1


def test_c7_r1():
    # [R1/normal] Sub-array de soma mínima está no meio da lista (fica entre elementos positivos)
    assert minSubArraySum([5, -10, 3, 4]) == -10


def test_c8_r1():
    # [R1/normal] Sub-array de soma mínima é composto por vários elementos consecutivos negativos no meio da lista
    assert minSubArraySum([4, -2, -3, 5, 1]) == -5


def test_c9_r1():
    # [R1/normal] Lista com zeros e negativos; o sub-array de soma mínima deve incluir o negativo sem somar positivos
    assert minSubArraySum([0, -1, 0, 2]) == -1


def test_c10_r1():
    # [R1/fronteira] Lista com valores grandes em magnitude, verificando que a soma mínima é corretamente calculada sem perda
    assert minSubArraySum([1000000, -1000000, 999999]) == -1000000


def test_c11_r1():
    # [R1/invalida] Lista vazia não possui sub-array não vazio, portanto a função não tem resultado válido e deve sinalizar erro
    with pytest.raises(ValueError):
        minSubArraySum([])
