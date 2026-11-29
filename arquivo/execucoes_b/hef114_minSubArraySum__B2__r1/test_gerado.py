"""Testes gerados pela condição B2 (agente v2) para hef114_minSubArraySum."""

import math

import pytest

from alvo import minSubArraySum


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: menor soma de sub-array em lista mista de positivos
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos negativos, a menor soma é a soma de todos
    assert minSubArraySum([-1, -2, -3]) == -6


def test_c3_r1():
    # [R1/normal] Único elemento positivo: o menor sub-array não vazio é o próprio elemento
    assert minSubArraySum([5]) == 5


def test_c4_r1():
    # [R1/normal] Único elemento negativo: retorna o próprio elemento
    assert minSubArraySum([-7]) == -7


def test_c5_r1():
    # [R1/normal] Único elemento zero
    assert minSubArraySum([0]) == 0


def test_c6_r1():
    # [R1/normal] Todos os elementos positivos: o menor sub-array é o menor elemento isolado
    assert minSubArraySum([3, 1, 4, 1, 5]) == 1


def test_c7_r1():
    # [R1/normal] Sub-array negativo no meio de elementos positivos
    assert minSubArraySum([5, -3, 4]) == -3


def test_c8_r1():
    # [R1/normal] Sub-array contíguo de múltiplos elementos negativos é o mínimo
    assert minSubArraySum([3, -4, -2, 5]) == -6


def test_c9_r1():
    # [R1/normal] Soma de um trecho intermediário negativo é menor que qualquer elemento isolado
    assert minSubArraySum([1, -2, -3, 4]) == -5


def test_c10_r1():
    # [R1/normal] Mistura de positivos e negativos com menor sub-array no início
    assert minSubArraySum([-10, 2, 3]) == -10


def test_c11_r1():
    # [R1/normal] Menor sub-array localizado no final da lista
    assert minSubArraySum([4, 6, 2, -8]) == -8


def test_c12_r1():
    # [R1/normal] Elementos zero com um negativo: o negativo define o mínimo
    assert minSubArraySum([0, 0, -1, 0]) == -1


def test_c13_r1():
    # [R1/normal] Lista apenas com zeros
    assert minSubArraySum([0, 0, 0]) == 0


def test_c14_r1():
    # [R1/normal] Sub-array de soma negativa maior que qualquer elemento isolado não é escolhido indevidamente
    assert minSubArraySum([-2, 1, -2, 1]) == -2


def test_c15_r1():
    # [R1/normal] Soma de sub-array que engloba vários negativos vence elementos isolados
    assert minSubArraySum([-5, -5, 10]) == -10


def test_c16_r1():
    # [R1/normal] Valores grandes negativos e positivos
    assert minSubArraySum([1000, -2000, 500, -100]) == -2000


def test_c17_r1():
    # [R1/fronteira] Dois elementos, ambos positivos
    assert minSubArraySum([1, 2]) == 1


def test_c18_r1():
    # [R1/fronteira] Dois elementos, ambos negativos: soma dos dois
    assert minSubArraySum([-1, -2]) == -3


def test_c19_r1():
    # [R1/fronteira] Dois elementos de sinais opostos: o negativo isolado é o mínimo
    assert minSubArraySum([-1, 2]) == -1


def test_c20_r1():
    # [R1/fronteira] Soma zero entre elementos de sinais opostos: sub-array isolado negativo é o mínimo
    assert minSubArraySum([3, -3]) == -3


def test_c21_r1():
    # [R1/fronteira] Lista vazia não possui sub-array não vazio
    with pytest.raises(ValueError):
        minSubArraySum([])
