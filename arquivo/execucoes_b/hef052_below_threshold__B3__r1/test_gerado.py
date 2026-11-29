"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef052_below_threshold."""

import math

import pytest

from alvo import below_threshold


def test_c1_r1():
    # [R1/normal] Todos os números bem abaixo do limite retornam True (exemplo da docstring)
    r = below_threshold([1, 2, 4, 10], 100)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Um número acima do limite faz retornar False (exemplo da docstring)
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
    # [R1/normal] Lista com números negativos, todos abaixo do limite zero
    r = below_threshold([-5, -3, -10], 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Lista com mistura de negativos e positivos, todos abaixo do limite
    r = below_threshold([-2, 4, -1, 3], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] Um valor negativo acima de um limite negativo faz retornar False
    r = below_threshold([-1, -8, -3], -5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] Um único elemento acima do limite no meio da lista faz retornar False
    r = below_threshold([1, 2, 99, 3], 10)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Números repetidos todos abaixo do limite
    r = below_threshold([4, 4, 4, 4], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Lista ordenada decrescente com todos os valores abaixo do limite
    r = below_threshold([9, 7, 5, 1], 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Elemento de valor zero com limite positivo
    r = below_threshold([0, 0, 1], 2)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/fronteira] Elemento igual ao limite (lado superior da fronteira): deve retornar False pois a regra exige estritamente abaixo
    r = below_threshold([1, 5, 3], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] Elemento um a menos que o limite (lado inferior da fronteira) retorna True
    r = below_threshold([1, 4, 3], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/fronteira] Elemento um a mais que o limite (lado superior da fronteira) retorna False
    r = below_threshold([1, 6, 3], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] Lista de um único elemento igual ao limite retorna False
    r = below_threshold([10], 10)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] Lista de um único elemento um abaixo do limite retorna True
    r = below_threshold([9], 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] Limite zero com elemento -1 (abaixo de zero) retorna True
    r = below_threshold([-1], 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/fronteira] Limite zero com elemento zero (igual ao limite) retorna False
    r = below_threshold([0], 0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/fronteira] Limite negativo com elemento igual ao limite retorna False
    r = below_threshold([-3, -4], -3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/fronteira] Limite negativo com todos os elementos um abaixo do limite retorna True
    r = below_threshold([-4, -5], -3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/fronteira] Um elemento igual ao limite no final da lista faz retornar False
    r = below_threshold([1, 2, 3, 7], 7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/invalida] Lista vazia: a regra não define resultado explícito, mas 'todos abaixo' é vacuamente verdadeiro; caso de borda de entrada vazia
    r = below_threshold([], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c23_r1():
    # [R1/invalida] Lista vazia com limite negativo, mesma borda de lista vazia
    r = below_threshold([], -10)
    assert type(r).__name__ == 'bool'
    assert r == True
