"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef114_minSubArraySum."""

import math

import pytest

from alvo import minSubArraySum


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: menor soma de subarray com valores positivos (resultado é um único elemento)
    r = minSubArraySum([2, 3, 4, 1, 2, 4])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos negativos, menor soma é a soma total
    r = minSubArraySum([-1, -2, -3])
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c3_r1():
    # [R1/normal] Subarray mínimo no meio da lista, com negativos cercados por positivos
    r = minSubArraySum([3, -4, 2, -1, 5])
    assert type(r).__name__ == 'int'
    assert r == -4


def test_c4_r1():
    # [R1/normal] Mistura de sinais em que o melhor subarray é um bloco negativo contíguo
    r = minSubArraySum([5, -2, -3, 4, -1])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c5_r1():
    # [R1/normal] Lista de tamanho 2 com ambos positivos
    r = minSubArraySum([7, 9])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c6_r1():
    # [R1/normal] Lista de tamanho 2 com ambos negativos
    r = minSubArraySum([-7, -9])
    assert type(r).__name__ == 'int'
    assert r == -16


def test_c7_r1():
    # [R1/normal] Lista de tamanho 2 com sinais opostos
    r = minSubArraySum([-5, 3])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c8_r1():
    # [R1/normal] Elementos repetidos com soma mínima formada por bloco negativo
    r = minSubArraySum([-2, -2, 1, -2])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c9_r1():
    # [R1/normal] Zeros intercalados com positivos: mínimo é zero
    r = minSubArraySum([0, 4, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Lista com zeros e negativo: subarray negativo isolado é o mínimo
    r = minSubArraySum([0, -3, 0])
    assert type(r).__name__ == 'int'
    assert r == -3


def test_c11_r1():
    # [R1/normal] Negativo grande isolado no início seguido de positivos
    r = minSubArraySum([-10, 1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == -10


def test_c12_r1():
    # [R1/normal] Negativo grande isolado no final precedido de positivos
    r = minSubArraySum([1, 2, 3, -10])
    assert type(r).__name__ == 'int'
    assert r == -10


def test_c13_r1():
    # [R1/fronteira] Lista com um único elemento positivo (menor tamanho válido): o próprio elemento
    r = minSubArraySum([5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c14_r1():
    # [R1/fronteira] Lista com um único elemento negativo (menor tamanho válido)
    r = minSubArraySum([-5])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c15_r1():
    # [R1/fronteira] Lista com um único zero
    r = minSubArraySum([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Subarray mínimo de soma exatamente zero entre valores não nulos
    r = minSubArraySum([4, -4, 1])
    assert type(r).__name__ == 'int'
    assert r == -4


def test_c17_r1():
    # [R1/fronteira] Todos iguais e positivos: mínimo é o menor elemento (subarray unitário)
    r = minSubArraySum([3, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c18_r1():
    # [R1/fronteira] Todos iguais e negativos: mínimo é a soma de todos
    r = minSubArraySum([-3, -3, -3])
    assert type(r).__name__ == 'int'
    assert r == -9


def test_c19_r1():
    # [R1/fronteira] Lista com apenas um valor negativo repetido dois vezes intercalado a positivo
    r = minSubArraySum([-1, 10, -1])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c21_r1():
    # [R1/invalida] Entrada que não é lista de inteiros (string), fora do domínio definido
    r = minSubArraySum('abc')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c22_r1():
    # [R1/invalida] Elemento não inteiro (float) dentro da lista, fora do domínio de inteiros
    r = minSubArraySum([1, 2.5, 3])
    assert type(r).__name__ == 'int'
    assert r == 1
