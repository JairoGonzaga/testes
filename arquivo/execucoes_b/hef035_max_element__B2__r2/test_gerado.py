"""Testes gerados pela condição B2 (agente v2) para hef035_max_element."""

import math

import pytest

from alvo import max_element


def test_c1_r1():
    # [R1/normal] Lista de inteiros positivos crescente: retorna o último (maior) elemento
    assert max_element([1, 2, 3]) == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com negativos, repetidos e máximo no meio da lista
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_c3_r1():
    # [R1/normal] Lista decrescente: o maior elemento está na primeira posição
    assert max_element([9, 7, 4, 1]) == 9


def test_c4_r1():
    # [R1/normal] Maior elemento no meio da lista
    assert max_element([1, 50, 3, 4]) == 50


def test_c5_r1():
    # [R1/normal] Lista com apenas números negativos: retorna o de maior valor (menos negativo)
    assert max_element([-10, -3, -7, -1, -20]) == -1


def test_c6_r1():
    # [R1/normal] Lista com números negativos e positivos misturados
    assert max_element([-4, 0, 6, -2, 5]) == 6


def test_c7_r1():
    # [R1/normal] Lista com zeros e negativos: maior é zero
    assert max_element([0, -1, -5, 0, -2]) == 0


def test_c8_r1():
    # [R1/normal] Lista com valores de ponto flutuante
    assert max_element([1.5, 2.25, 0.75, 2.0]) == pytest.approx(2.25)


def test_c9_r1():
    # [R1/normal] Lista com ponto flutuante negativo e positivo
    assert max_element([-0.5, -1.25, 0.1]) == pytest.approx(0.1)


def test_c10_r1():
    # [R1/normal] Lista com valores repetidos do máximo: retorna o valor máximo
    assert max_element([4, 8, 8, 2, 8]) == 8


def test_c11_r1():
    # [R1/normal] Lista de strings: o máximo lexicográfico
    assert max_element(['apple', 'pear', 'banana']) == 'pear'


def test_c12_r1():
    # [R1/normal] Lista de inteiros muito grandes
    assert max_element([10**30, 10**20, 5]) == 10**30


def test_c13_r1():
    # [R1/fronteira] Lista com um único elemento: retorna esse próprio elemento
    assert max_element([42]) == 42


def test_c14_r1():
    # [R1/fronteira] Lista com um único elemento negativo
    assert max_element([-7]) == -7


def test_c15_r1():
    # [R1/fronteira] Lista com dois elementos, o maior no segundo índice
    assert max_element([2, 9]) == 9


def test_c16_r1():
    # [R1/fronteira] Lista com dois elementos iguais
    assert max_element([3, 3]) == 3


def test_c17_r1():
    # [R1/fronteira] Lista com todos os elementos iguais
    assert max_element([5, 5, 5, 5]) == 5


def test_c18_r1():
    # [R1/fronteira] Lista com infinito positivo como maior valor
    assert max_element([1, float('inf'), 0]) == float('inf')


def test_c19_r1():
    # [R1/fronteira] Lista com infinito negativo: não é o máximo quando há outros valores
    assert max_element([float('-inf'), -3, -8]) == -3


def test_c20_r1():
    # [R1/invalida] Lista vazia não possui elemento máximo: a função deve sinalizar erro
    with pytest.raises(ValueError):
        max_element([])
