"""Testes gerados pela condição B2 (agente v2) para hef114_minSubArraySum."""

import math

import pytest

from alvo import minSubArraySum


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: menor soma de sub-array em lista mista de positivos
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos negativos, a menor soma é o sub-array inteiro
    assert minSubArraySum([-1, -2, -3]) == -6


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento positivo: o único sub-array não vazio é o próprio elemento
    assert minSubArraySum([5]) == 5


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento negativo
    assert minSubArraySum([-7]) == -7


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento zero
    assert minSubArraySum([0]) == 0


def test_c6_r1():
    # [R1/normal] Todos os elementos positivos: a menor soma é o menor elemento isolado
    assert minSubArraySum([3, 1, 4, 1, 5]) == 1


def test_c7_r1():
    # [R1/normal] Sub-array negativo no meio de elementos positivos
    assert minSubArraySum([1, 2, -10, 3, 4]) == -10


def test_c8_r1():
    # [R1/normal] Sub-array de soma mínima é contíguo e composto por vários elementos negativos
    assert minSubArraySum([3, -4, -5, 6, -1]) == -9


def test_c9_r1():
    # [R1/normal] Soma mínima começa no primeiro elemento e termina antes do final
    assert minSubArraySum([-5, -1, 10, 2]) == -6


def test_c10_r1():
    # [R1/normal] Soma mínima termina no último elemento
    assert minSubArraySum([10, 2, -3, -8]) == -11


def test_c11_r1():
    # [R1/normal] Mistura de positivos e negativos em que o mínimo é um elemento isolado negativo
    assert minSubArraySum([4, -2, 7, -9, 3]) == -9


def test_c12_r1():
    # [R1/normal] Zeros entre positivos: o mínimo é zero, não há soma negativa
    assert minSubArraySum([0, 2, 0, 5]) == 0


def test_c13_r1():
    # [R1/normal] Lista com zeros e negativos: o sub-array de soma mínima inclui o negativo
    assert minSubArraySum([0, -3, 0]) == -3


def test_c14_r1():
    # [R1/normal] Dois elementos iguais negativos
    assert minSubArraySum([-2, -2]) == -4


def test_c15_r1():
    # [R1/normal] Valores grandes positivos e negativos
    assert minSubArraySum([1000000, -2000000, 500000]) == -2000000


def test_c16_r1():
    # [R1/normal] Soma mínima de sub-array longo que não é o menor elemento isolado
    assert minSubArraySum([5, -1, -1, -1, 5]) == -3


def test_c17_r1():
    # [R1/fronteira] Valores grandes que excedem 32 bits, sem perda de precisão
    assert minSubArraySum([10**30, -10**31]) == -10**31


def test_c18_r1():
    # [R1/invalida] Lista vazia não possui sub-array não vazio, a regra não define resultado válido
    with pytest.raises(ValueError):
        minSubArraySum([])


def test_c19_r1():
    # [R1/invalida] Entrada que não é lista de inteiros (string) não é um array de inteiros
    with pytest.raises(TypeError):
        minSubArraySum('abc')


def test_c20_r1():
    # [R1/invalida] Elemento não inteiro (string) dentro da lista de inteiros
    with pytest.raises(TypeError):
        minSubArraySum([1, '2', 3])
