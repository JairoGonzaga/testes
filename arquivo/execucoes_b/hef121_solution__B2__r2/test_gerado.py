"""Testes gerados pela condição B2 (agente v2) para hef121_solution."""

import math

import pytest

from alvo import solution


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: elementos ímpares em posições pares (índices 0 e 2) são 5 e 7, soma 12
    assert solution([5, 8, 7, 1]) == 12


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos ímpares em posições pares (índices 0,2,4), soma 9
    assert solution([3, 3, 3, 3, 3]) == 9


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: o único elemento ímpar (13) está em posição ímpar e 321 está em posição ímpar, retorno 0
    assert solution([30, 13, 24, 321]) == 0


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento ímpar na posição 0 (par), deve ser somado
    assert solution([7]) == 7


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento par na posição 0, nenhum ímpar em posição par, retorno 0
    assert solution([8]) == 0


def test_c6_r1():
    # [R1/fronteira] Lista de tamanho 2 com ímpar na posição 1 (ímpar) e par na 0: nenhum ímpar em posição par, retorno 0
    assert solution([2, 9]) == 0


def test_c7_r1():
    # [R1/fronteira] Lista de tamanho 2 com ímpar na posição 0 e par na 1: soma o ímpar da posição 0
    assert solution([9, 2]) == 9


def test_c8_r1():
    # [R1/normal] Ímpares apenas em posições ímpares (índices 1 e 3), retorno 0
    assert solution([2, 1, 4, 3, 6]) == 0


def test_c9_r1():
    # [R1/normal] Lista somente com pares, retorno 0
    assert solution([2, 4, 6, 8]) == 0


def test_c10_r1():
    # [R1/normal] Posições pares com ímpares de valores variados: 1+5+9 = 15 (índices 0,2,4), posições ímpares ignoradas
    assert solution([1, 2, 5, 4, 9, 6]) == 15


def test_c11_r1():
    # [R1/normal] Ímpares negativos em posições pares devem ser somados: -3 + -5 = -8
    assert solution([-3, 2, -5, 4]) == -8


def test_c12_r1():
    # [R1/normal] Mistura de negativo e positivo em posições pares: -3 + 5 = 2
    assert solution([-3, 0, 5]) == 2


def test_c13_r1():
    # [R1/normal] Zero é par e não deve contribuir; ímpar em posição par soma normalmente
    assert solution([0, 1, 0, 3]) == 0


def test_c14_r1():
    # [R1/normal] Zero em posição par não altera a soma de ímpares em posições pares: 0+5+0+7 -> ímpares 5 e 7 = 12
    assert solution([0, 5, 0, 7]) == 12


def test_c15_r1():
    # [R1/normal] Lista de tamanho ímpar, todos ímpares: soma dos índices pares 1+1+1 = 3
    assert solution([1, 1, 1]) == 3


def test_c16_r1():
    # [R1/normal] Lista de tamanho par com ímpares em todas posições pares: 11 + 13 = 24
    assert solution([11, 2, 13, 4]) == 24


def test_c17_r1():
    # [R1/normal] Valores grandes ímpares em posições pares devem ser somados sem overflow
    assert solution([1000001, 0, 999999]) == 2000000


def test_c18_r1():
    # [R1/normal] Ímpar grande isolado em posição par: 10**30 + 1 é ímpar
    assert solution([10**30 + 1]) == 10**30 + 1


def test_c19_r1():
    # [R1/normal] Apenas o primeiro elemento é ímpar e está em posição par, lista de tamanho 5 com demais pares: soma 3
    assert solution([3, 2, 4, 6, 8]) == 3


def test_c20_r1():
    # [R1/normal] Ímpar no último índice par de lista longa: índices 0,2,4,6 contêm ímpares 1,1,1,1, soma 4
    assert solution([1, 2, 1, 2, 1, 2, 1, 2]) == 4


def test_c21_r1():
    # [R1/invalida] Lista vazia viola a pré-condição de lista não vazia; a função não deve aceitar entrada vazia
    with pytest.raises(Exception):
        solution([])
