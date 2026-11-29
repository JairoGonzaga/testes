"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef000_has_close_elements."""

import math

import pytest

from alvo import has_close_elements


def test_c1_r1():
    # [R1/normal] exemplo da docstring: nenhum par de números fica mais perto que o limiar
    r = has_close_elements([1.0, 2.0, 3.0], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] exemplo da docstring: existe um par (2.8 e 3.0) mais próximo que o limiar
    r = has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] par de números próximos no início da lista
    r = has_close_elements([1.0, 1.1, 5.0], 0.2)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] par próximo no fim da lista
    r = has_close_elements([1.0, 5.0, 9.0, 9.05], 0.1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] números distantes entre si, com limiar pequeno
    r = has_close_elements([10.0, 20.0, 30.0, 40.0], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] números negativos com par próximo
    r = has_close_elements([-3.0, -2.95, 4.0], 0.1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] números negativos sem par próximo
    r = has_close_elements([-10.0, -5.0, 0.0], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] números inteiros com par próximo
    r = has_close_elements([1, 4, 7, 8], 1.5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] números repetidos, distância zero menor que qualquer limiar positivo
    r = has_close_elements([2.0, 2.0, 9.0], 0.1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] par próximo cruzando zero
    r = has_close_elements([-0.05, 3.0, 0.02], 0.1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] lista com um único elemento não forma par
    r = has_close_elements([5.0], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] lista vazia não contém par
    r = has_close_elements([], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] par com distância um pouco abaixo do limiar
    r = has_close_elements([0.0, 0.9], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] lista desordenada com par próximo não adjacente
    r = has_close_elements([9.0, 1.0, 5.0, 1.05], 0.1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] distância exatamente igual ao limiar (abaixo do limiar estrito: não conta)
    r = has_close_elements([1.0, 2.0], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] distância logo abaixo do limiar (conta)
    r = has_close_elements([1.0, 1.99], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] distância logo acima do limiar (não conta)
    r = has_close_elements([1.0, 2.01], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] limiar zero: nenhum par é mais próximo que zero, mesmo com repetidos
    r = has_close_elements([3.0, 3.0], 0.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/fronteira] dois elementos apenas, distância dentro do limiar
    r = has_close_elements([0.0, 0.5], 0.6)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/invalida] limiar negativo: nenhuma distância é menor que um limiar negativo
    r = has_close_elements([1.0, 1.0], -0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] vários pares, apenas um deles dentro do limiar
    r = has_close_elements([0.0, 10.0, 20.0, 20.4, 30.0], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] lista ordenada crescente sem par próximo
    r = has_close_elements([1.0, 2.0, 4.0, 8.0, 16.0], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == False
