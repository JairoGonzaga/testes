"""Testes gerados pela condição B2 (agente v2) para hef114_minSubArraySum."""

import math

import pytest

from alvo import minSubArraySum


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: menor soma de sub-array com valores positivos e negativos mistos; o menor sub-array é [1]
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os valores negativos; o menor sub-array é o próprio array inteiro
    assert minSubArraySum([-1, -2, -3]) == -6


def test_c3_r1():
    # [R1/normal] Array com um único elemento positivo: o único sub-array não vazio é o próprio elemento
    assert minSubArraySum([5]) == 5


def test_c4_r1():
    # [R1/normal] Array com um único elemento negativo
    assert minSubArraySum([-7]) == -7


def test_c5_r1():
    # [R1/normal] Array com um único elemento zero
    assert minSubArraySum([0]) == 0


def test_c6_r1():
    # [R1/normal] Todos os elementos positivos: o menor sub-array é o menor elemento isolado
    assert minSubArraySum([3, 1, 4, 1, 5]) == 1


def test_c7_r1():
    # [R1/normal] Sub-array negativo no meio, cercado por positivos; a menor soma é [-5]
    assert minSubArraySum([4, -5, 4]) == -5


def test_c8_r1():
    # [R1/normal] Sub-array de múltiplos elementos com soma mínima: [-3, -4] soma -7, menor que qualquer elemento isolado
    assert minSubArraySum([2, -3, -4, 1]) == -7


def test_c9_r1():
    # [R1/normal] Sub-array mínimo que começa no início do array
    assert minSubArraySum([-10, 2, 3]) == -10


def test_c10_r1():
    # [R1/normal] Sub-array mínimo que termina no fim do array
    assert minSubArraySum([3, 2, -10]) == -10


def test_c11_r1():
    # [R1/normal] Soma de sub-array negativa é menor que um elemento negativo isolado: [-1, -1, -1] soma -3
    assert minSubArraySum([-1, -1, -1]) == -3


def test_c12_r1():
    # [R1/normal] Zeros misturados com negativos: o mínimo é o elemento negativo isolado
    assert minSubArraySum([0, -2, 0, 1]) == -2


def test_c13_r1():
    # [R1/normal] Array com somente zeros: a menor soma possível é 0
    assert minSubArraySum([0, 0, 0]) == 0


def test_c14_r1():
    # [R1/normal] Sub-array de soma mínima com elementos negativos dispersos: [-2, 5, -2] soma 1, mas [-2] soma -2 e é a escolha correta
    assert minSubArraySum([-2, 5, -2]) == -2


def test_c15_r1():
    # [R1/normal] Sub-array de soma mínima em trecho interno com mistura de sinais: [-4, -6] soma -10 entre positivos
    assert minSubArraySum([1, 8, -4, -6, 2]) == -10


def test_c16_r1():
    # [R1/fronteira] Valores grandes positivos e negativos: menor soma é o próprio elemento negativo de maior magnitude em módulo
    assert minSubArraySum([1000000, -999999, 3]) == -999999


def test_c17_r1():
    # [R1/fronteira] Inteiros de magnitude muito grande (além de 64 bits) sem perda de precisão
    assert minSubArraySum([10**30, -(10**30), 1]) == -(10**30)


def test_c18_r1():
    # [R1/fronteira] Array com dois elementos, ambos positivos: resultado é o menor elemento
    assert minSubArraySum([7, 2]) == 2


def test_c19_r1():
    # [R1/fronteira] Array com dois elementos, ambos negativos: a soma dos dois é a menor
    assert minSubArraySum([-3, -4]) == -7


def test_c20_r1():
    # [R1/fronteira] Array vazio: não há sub-array não vazio, portanto a entrada é inválida
    with pytest.raises(ValueError):
        minSubArraySum([])


def test_c21_r1():
    # [R1/invalida] Entrada que não é uma lista de inteiros (string) não é um array válido de inteiros
    with pytest.raises(TypeError):
        minSubArraySum('abc')


def test_c22_r1():
    # [R1/invalida] Entrada nula não é um array de inteiros
    with pytest.raises(TypeError):
        minSubArraySum(None)
