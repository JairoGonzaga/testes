"""Testes gerados pela condição B (agente) para hef114_minSubArraySum."""

import math

import pytest

from alvo import minSubArraySum


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: a menor soma de sub-array não vazio é 1 (sub-array [1])
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos negativos; a menor soma é a soma de todo o array (-6)
    assert minSubArraySum([-1, -2, -3]) == -6


def test_c3_r1():
    # [R1/fronteira] Array com um único elemento positivo: o único sub-array não vazio é o próprio elemento
    assert minSubArraySum([5]) == 5


def test_c4_r1():
    # [R1/fronteira] Array com um único elemento negativo: o único sub-array não vazio é o próprio elemento
    assert minSubArraySum([-7]) == -7


def test_c5_r1():
    # [R1/fronteira] Array com um único elemento zero
    assert minSubArraySum([0]) == 0


def test_c6_r1():
    # [R1/normal] Array com elementos mistos: o sub-array de menor soma é [-5, -2] (soma -7)
    assert minSubArraySum([3, -5, -2, 4, 1]) == -7


def test_c7_r1():
    # [R1/normal] Todos os elementos positivos: a menor soma é o menor elemento isolado
    assert minSubArraySum([10, 2, 8, 6]) == 2


def test_c8_r1():
    # [R1/normal] Array com zeros e positivos: a menor soma é 0 (sub-array composto apenas por zero)
    assert minSubArraySum([0, 4, 0, 9]) == 0


def test_c9_r1():
    # [R1/normal] O sub-array de menor soma pode estar no meio do array, não nas extremidades
    assert minSubArraySum([4, -10, 3, 1]) == -10


def test_c10_r1():
    # [R1/invalida] Array vazio: não existe sub-array não vazio, portanto a regra não se aplica e deve haver erro
    with pytest.raises(ValueError):
        minSubArraySum([])
