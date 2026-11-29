"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef114_minSubArraySum."""

import math

import pytest

from alvo import minSubArraySum


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: menor subarray é [1]
    r = minSubArraySum([2, 3, 4, 1, 2, 4])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Todos negativos: a soma mínima é a soma de todos
    r = minSubArraySum([-1, -2, -3])
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c3_r1():
    # [R1/normal] Lista com um único elemento positivo
    r = minSubArraySum([5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c4_r1():
    # [R1/normal] Lista com um único elemento negativo
    r = minSubArraySum([-7])
    assert type(r).__name__ == 'int'
    assert r == -7


def test_c5_r1():
    # [R1/normal] Lista com um único zero
    r = minSubArraySum([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] Todos positivos: o menor subarray é o menor elemento
    r = minSubArraySum([3, 1, 4, 2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] Mistura com subarray negativo no meio
    r = minSubArraySum([3, -5, 2, -1, 4])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c8_r1():
    # [R1/normal] Subarray mínimo formado por dois elementos negativos consecutivos
    r = minSubArraySum([4, -2, -3, 5])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c9_r1():
    # [R1/normal] Subarray mínimo no início da lista
    r = minSubArraySum([-10, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == -10


def test_c10_r1():
    # [R1/normal] Subarray mínimo no fim da lista
    r = minSubArraySum([1, 2, -10])
    assert type(r).__name__ == 'int'
    assert r == -10


def test_c11_r1():
    # [R1/normal] Lista com zeros: mínimo é 0 quando todos são não negativos
    r = minSubArraySum([0, 2, 0, 3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/normal] Soma mínima do subarray inteiro com elementos alternados
    r = minSubArraySum([-1, 2, -1])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c13_r1():
    # [R1/normal] Elementos repetidos negativos
    r = minSubArraySum([-2, -2, -2])
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c14_r1():
    # [R1/normal] Subarray mínimo de tamanho intermediário
    r = minSubArraySum([5, -1, -2, 6, 1])
    assert type(r).__name__ == 'int'
    assert r == -3


def test_c15_r1():
    # [R1/fronteira] Menor valor negativo unitário como único elemento negativo
    r = minSubArraySum([1, -1, 1])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c16_r1():
    # [R1/fronteira] Lista de dois elementos, ambos positivos
    r = minSubArraySum([1, 2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/fronteira] Lista de dois elementos, ambos negativos
    r = minSubArraySum([-1, -2])
    assert type(r).__name__ == 'int'
    assert r == -3


def test_c18_r1():
    # [R1/fronteira] Lista de dois elementos de sinais opostos
    r = minSubArraySum([-3, 4])
    assert type(r).__name__ == 'int'
    assert r == -3


def test_c19_r1():
    # [R1/fronteira] Subarray mínimo empata com um elemento isolado
    r = minSubArraySum([2, -2, 3])
    assert type(r).__name__ == 'int'
    assert r == -2


def test_c20_r1():
    # [R1/fronteira] Soma mínima de zero obtida por soma de positivo e negativo
    r = minSubArraySum([5, -5, 3])
    assert type(r).__name__ == 'int'
    assert r == -5
