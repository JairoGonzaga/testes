"""Testes gerados pela condição B2 (agente v2) para hef052_below_threshold."""

import math

import pytest

from alvo import below_threshold


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: todos os valores abaixo do limite retorna True
    assert below_threshold([1, 2, 4, 10], 100) == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: um valor acima do limite retorna False
    assert below_threshold([1, 20, 4, 10], 5) == False


def test_c3_r1():
    # [R1/normal] Lista com um único elemento abaixo do limite
    assert below_threshold([3], 10) == True


def test_c4_r1():
    # [R1/normal] Lista com um único elemento acima do limite
    assert below_threshold([30], 10) == False


def test_c5_r1():
    # [R1/normal] Todos os elementos iguais ao limite retorna False, pois devem ser estritamente menores
    assert below_threshold([5, 5, 5], 5) == False


def test_c6_r1():
    # [R1/fronteira] Um elemento exatamente igual ao limite (um lado do limite) retorna False
    assert below_threshold([1, 2, 10], 10) == False


def test_c7_r1():
    # [R1/fronteira] Um elemento um inteiro abaixo do limite (outro lado do limite) retorna True
    assert below_threshold([1, 2, 9], 10) == True


def test_c8_r1():
    # [R1/fronteira] Um elemento um inteiro acima do limite retorna False
    assert below_threshold([1, 2, 11], 10) == False


def test_c9_r1():
    # [R1/normal] Lista vazia: não há elemento que viole a condição (vacuamente verdadeiro)
    assert below_threshold([], 10) == True


def test_c10_r1():
    # [R1/normal] Limite zero com todos os elementos positivos retorna False
    assert below_threshold([1, 2, 3], 0) == False


def test_c11_r1():
    # [R1/normal] Limite zero com todos os elementos negativos retorna True
    assert below_threshold([-1, -5, -10], 0) == True


def test_c12_r1():
    # [R1/normal] Números negativos abaixo de um limite negativo
    assert below_threshold([-10, -20, -30], -5) == True


def test_c13_r1():
    # [R1/fronteira] Elemento negativo igual ao limite negativo retorna False
    assert below_threshold([-10, -5], -5) == False


def test_c14_r1():
    # [R1/normal] Mistura de negativos, zero e positivos, todos abaixo do limite
    assert below_threshold([-3, 0, 2, 4], 5) == True


def test_c15_r1():
    # [R1/normal] Mistura com um positivo acima do limite no meio da lista
    assert below_threshold([-3, 0, 7, 4], 5) == False


def test_c16_r1():
    # [R1/normal] Elemento maior que o limite no final da lista é detectado
    assert below_threshold([1, 2, 3, 4, 100], 50) == False


def test_c17_r1():
    # [R1/normal] Elemento maior que o limite no início da lista é detectado
    assert below_threshold([100, 1, 2, 3, 4], 50) == False


def test_c18_r1():
    # [R1/normal] Lista com elementos repetidos todos abaixo do limite
    assert below_threshold([2, 2, 2, 2], 3) == True


def test_c19_r1():
    # [R1/normal] Valores grandes, todos abaixo de um limite grande
    assert below_threshold([10**6, 10**7, 999999], 10**8) == True


def test_c20_r1():
    # [R1/fronteira] Valor grande exatamente igual ao limite grande retorna False
    assert below_threshold([10**6, 10**8], 10**8) == False


def test_c21_r1():
    # [R1/normal] Limite muito grande com elemento exatamente um abaixo retorna True
    assert below_threshold([10**30 - 1], 10**30) == True


def test_c22_r1():
    # [R1/normal] Limite grande com elemento exatamente igual retorna False
    assert below_threshold([10**30], 10**30) == False


def test_c23_r1():
    # [R1/normal] Lista com apenas zeros e limite positivo retorna True
    assert below_threshold([0, 0, 0], 1) == True


def test_c24_r1():
    # [R1/invalida] Limite não numérico (string) deve causar erro de tipo na comparação
    with pytest.raises(TypeError):
        below_threshold([1, 2], '10')
