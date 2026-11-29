"""Testes gerados pela condição B (agente) para hef114_minSubArraySum."""

import math

import pytest

from alvo import minSubArraySum


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: a menor soma de sub-array em [2, 3, 4, 1, 2, 4] é 1 (sub-array [1])
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos negativos; a menor soma é a do sub-array completo [-1, -2, -3] = -6
    assert minSubArraySum([-1, -2, -3]) == -6


def test_c3_r1():
    # [R1/fronteira] Array com um único elemento positivo; o único sub-array não vazio é o próprio elemento
    assert minSubArraySum([5]) == 5


def test_c4_r1():
    # [R1/fronteira] Array com um único elemento negativo; o único sub-array não vazio é o próprio elemento
    assert minSubArraySum([-7]) == -7


def test_c5_r1():
    # [R1/normal] Mistura de positivos e negativos; o sub-array de menor soma é [-5, 2] com soma -3, ou [-5] com soma -5, sendo -5 o mínimo
    assert minSubArraySum([3, -5, 2, 4]) == -5


def test_c6_r1():
    # [R1/normal] Sub-array de menor soma no meio do array: [-4, -2] soma -6, menor que qualquer elemento isolado
    assert minSubArraySum([1, -4, -2, 3]) == -6


def test_c7_r1():
    # [R1/normal] Todos os elementos iguais e positivos; o mínimo é o próprio valor
    assert minSubArraySum([4, 4, 4]) == 4


def test_c8_r1():
    # [R1/normal] Zeros e positivos; o mínimo é 0 (sub-array [0])
    assert minSubArraySum([0, 3, 0, 2]) == 0


def test_c9_r1():
    # [R1/normal] Valores grandes que excedem o intervalo de 32 bits, verificando que a soma é exata
    assert minSubArraySum([-10**12, 10**12, -10**12]) == -10**12 - 10**12 - 10**12
