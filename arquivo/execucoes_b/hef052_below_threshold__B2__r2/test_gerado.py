"""Testes gerados pela condição B2 (agente v2) para hef052_below_threshold."""

import math

import pytest

from alvo import below_threshold


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: todos os valores abaixo do limiar retorna True
    assert below_threshold([1, 2, 4, 10], 100) == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: um valor (20) acima do limiar retorna False
    assert below_threshold([1, 20, 4, 10], 5) == False


def test_c3_r1():
    # [R1/normal] Lista com um único elemento abaixo do limiar
    assert below_threshold([3], 5) == True


def test_c4_r1():
    # [R1/normal] Lista com um único elemento acima do limiar
    assert below_threshold([7], 5) == False


def test_c5_r1():
    # [R1/normal] Todos os elementos acima do limiar retorna False
    assert below_threshold([10, 20, 30], 5) == False


def test_c6_r1():
    # [R1/normal] Apenas o último elemento viola o limiar, retorna False
    assert below_threshold([1, 2, 3, 9], 5) == False


def test_c7_r1():
    # [R1/normal] Apenas o primeiro elemento viola o limiar, retorna False
    assert below_threshold([9, 1, 2, 3], 5) == False


def test_c8_r1():
    # [R1/normal] Números negativos abaixo do limiar positivo retornam True
    assert below_threshold([-5, -3, -1], 0) == True


def test_c9_r1():
    # [R1/normal] Limiar negativo com elementos negativos maiores que ele retorna False
    assert below_threshold([-1, -2, -3], -2) == False


def test_c10_r1():
    # [R1/normal] Limiar negativo com todos os elementos menores que ele retorna True
    assert below_threshold([-10, -20], -5) == True


def test_c11_r1():
    # [R1/normal] Lista com elementos repetidos todos abaixo do limiar
    assert below_threshold([2, 2, 2, 2], 3) == True


def test_c12_r1():
    # [R1/normal] Lista com elementos repetidos com um valor igual ao limiar retorna False
    assert below_threshold([2, 2, 3, 2], 3) == False


def test_c13_r1():
    # [R1/fronteira] Elemento exatamente igual ao limiar não é 'abaixo' do limiar, retorna False
    assert below_threshold([5], 5) == False


def test_c14_r1():
    # [R1/fronteira] Elemento um a menos que o limiar retorna True
    assert below_threshold([4], 5) == True


def test_c15_r1():
    # [R1/fronteira] Elemento um a mais que o limiar retorna False
    assert below_threshold([6], 5) == False


def test_c16_r1():
    # [R1/fronteira] Todos os elementos iguais ao limiar retornam False
    assert below_threshold([5, 5, 5], 5) == False


def test_c17_r1():
    # [R1/fronteira] Lista vazia: não há elementos fora do limiar, retorna True (vacuamente verdadeiro)
    assert below_threshold([], 5) == True


def test_c18_r1():
    # [R1/fronteira] Limiar zero com lista de elementos positivos e zero retorna False ao incluir zero
    assert below_threshold([1, 2, 0], 0) == False


def test_c19_r1():
    # [R1/fronteira] Limiar zero com elementos todos negativos retorna True
    assert below_threshold([-1, -2, -3], 0) == True


def test_c20_r1():
    # [R1/fronteira] Valores muito grandes abaixo de um limiar muito grande retornam True
    assert below_threshold([10**20, 10**21], 10**22) == True


def test_c21_r1():
    # [R1/fronteira] Valor muito grande igual ao limiar muito grande retorna False
    assert below_threshold([10**22], 10**22) == False


def test_c22_r1():
    # [R1/invalida] Lista não numérica (strings) não pode ser comparada com inteiro de limiar
    with pytest.raises(TypeError):
        below_threshold(['a', 'b'], 5)


def test_c23_r1():
    # [R1/invalida] Limiar None não pode ser comparado com números da lista
    with pytest.raises(TypeError):
        below_threshold([1, 2], None)
