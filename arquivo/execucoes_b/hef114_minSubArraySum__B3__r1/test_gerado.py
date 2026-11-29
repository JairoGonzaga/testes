"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef114_minSubArraySum."""

import math

import pytest

from alvo import minSubArraySum


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: menor soma de subarray com valores positivos e mistos
    r = minSubArraySum([2, 3, 4, 1, 2, 4])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os valores negativos, a menor soma é o subarray inteiro
    r = minSubArraySum([-1, -2, -3])
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c3_r1():
    # [R1/fronteira] Array com um único elemento positivo
    r = minSubArraySum([5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c4_r1():
    # [R1/fronteira] Array com um único elemento negativo
    r = minSubArraySum([-5])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c5_r1():
    # [R1/fronteira] Array com um único elemento zero
    r = minSubArraySum([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] Todos os valores positivos: o mínimo é o menor elemento isolado
    r = minSubArraySum([3, 1, 4, 1, 5])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] Subarray negativo no meio de valores positivos
    r = minSubArraySum([5, -3, 4])
    assert type(r).__name__ == 'int'
    assert r == -3


def test_c8_r1():
    # [R1/normal] Subarray de soma mínima no início do array
    r = minSubArraySum([-4, 1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == -4


def test_c9_r1():
    # [R1/normal] Subarray de soma mínima no fim do array
    r = minSubArraySum([1, 2, 3, -4])
    assert type(r).__name__ == 'int'
    assert r == -4


def test_c10_r1():
    # [R1/normal] Soma mínima de subarray com múltiplos elementos negativos consecutivos
    r = minSubArraySum([1, -2, -3, 4, -1])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c11_r1():
    # [R1/fronteira] Soma de dois elementos onde o mínimo é o próprio par
    r = minSubArraySum([-1, -1])
    assert type(r).__name__ == 'int'
    assert r == -2


def test_c12_r1():
    # [R1/normal] Zeros misturados com valores positivos
    r = minSubArraySum([0, 2, 0, 3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] Zeros misturados com valores negativos
    r = minSubArraySum([0, -2, 0, -3, 0])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c14_r1():
    # [R1/normal] Valores alternados de sinal, subarray negativo de tamanho dois
    r = minSubArraySum([2, -5, 1, -2, 3])
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c15_r1():
    # [R1/normal] Array com soma total negativa, mas subarray menor ainda mais negativo
    r = minSubArraySum([-2, 3, -4, 1])
    assert type(r).__name__ == 'int'
    assert r == -4


def test_c16_r1():
    # [R1/fronteira] Array com valores grandes em módulo
    r = minSubArraySum([1000, -1000, 500])
    assert type(r).__name__ == 'int'
    assert r == -1000


def test_c17_r1():
    # [R1/normal] Array de tamanho maior com mínimo em subarray interno
    r = minSubArraySum([3, 4, -10, 2, 1, -1, 5])
    assert type(r).__name__ == 'int'
    assert r == -10


def test_c18_r1():
    # [R1/normal] Array com todos os elementos iguais e negativos
    r = minSubArraySum([-7, -7, -7])
    assert type(r).__name__ == 'int'
    assert r == -21


def test_c19_r1():
    # [R1/normal] Array com todos os elementos iguais e positivos
    r = minSubArraySum([7, 7, 7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c21_r1():
    # [R1/normal] Mínimo é um único elemento negativo no meio de positivos
    r = minSubArraySum([4, 6, -9, 3])
    assert type(r).__name__ == 'int'
    assert r == -9


def test_c22_r1():
    # [R1/fronteira] Dois elementos, um positivo e um negativo
    r = minSubArraySum([3, -8])
    assert type(r).__name__ == 'int'
    assert r == -8


def test_c23_r1():
    # [R1/normal] Sequência crescente de inteiros positivos
    r = minSubArraySum([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c24_r1():
    # [R1/normal] Sequência decrescente com valores negativos
    r = minSubArraySum([-5, -4, -3, -2, -1])
    assert type(r).__name__ == 'int'
    assert r == -15
