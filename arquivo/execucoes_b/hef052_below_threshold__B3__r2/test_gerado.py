"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef052_below_threshold."""

import math

import pytest

from alvo import below_threshold


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: todos os números abaixo do limite, lista ascendente
    r = below_threshold([1, 2, 4, 10], 100)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: um número acima do limite, resultado False
    r = below_threshold([1, 20, 4, 10], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] Lista com um único elemento abaixo do limite
    r = below_threshold([3], 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Lista com um único elemento acima do limite
    r = below_threshold([30], 10)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] Lista com números negativos todos abaixo do limite
    r = below_threshold([-5, -3, -10], 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Lista com números negativos e um deles acima do limite negativo
    r = below_threshold([-5, -1, -10], -3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Números decimais (float) abaixo do limite
    r = below_threshold([0.5, 1.2, 2.9], 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Lista com números repetidos todos abaixo do limite
    r = below_threshold([2, 2, 2], 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] Maior elemento no final da lista, acima do limite
    r = below_threshold([1, 2, 9], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] Maior elemento no início da lista, acima do limite
    r = below_threshold([9, 1, 2], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/fronteira] Elemento exatamente igual ao limite (não é estritamente menor)
    r = below_threshold([1, 5, 3], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Todos os elementos menores que o limite por exatamente 1
    r = below_threshold([4, 3, 2], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] Elemento exatamente um acima do limite
    r = below_threshold([4, 6, 2], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Limite zero com elementos todos positivos
    r = below_threshold([1, 2, 3], 0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] Limite zero com um elemento igual a zero
    r = below_threshold([0, -1], 0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] Limite negativo com elemento igual ao limite
    r = below_threshold([-4, -6], -4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Lista de tamanho zero (vazia)
    r = below_threshold([], 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/fronteira] Lista vazia com limite negativo
    r = below_threshold([], -10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] Limite passado como argumento nomeado (kwargs)
    r = below_threshold([1, 2, 3], t=4)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Lista de tamanho grande (dezenas de elementos) todos abaixo do limite
    r = below_threshold([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 11)
    assert type(r).__name__ == 'bool'
    assert r == True
