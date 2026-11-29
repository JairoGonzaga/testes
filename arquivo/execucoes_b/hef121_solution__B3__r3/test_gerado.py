"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef121_solution."""

import math

import pytest

from alvo import solution


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ímpares em posições pares (índices 0 e 2) são 5 e 7, soma 12
    r = solution([5, 8, 7, 1])
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos ímpares em posições pares, soma 3+3+3 = 9
    r = solution([3, 3, 3, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhum ímpar em posição par, resultado 0
    r = solution([30, 13, 24, 321])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/fronteira] Lista de um único elemento ímpar na posição 0 (menor lista não vazia)
    r = solution([7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c5_r1():
    # [R1/fronteira] Lista de um único elemento par na posição 0; nenhum ímpar em posição par
    r = solution([4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/fronteira] Lista de dois elementos com ímpar apenas na posição 1 (ímpar mas posição ímpar)
    r = solution([2, 9])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/fronteira] Lista de dois elementos com ímpar na posição 0 e par na posição 1
    r = solution([9, 2])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c8_r1():
    # [R1/fronteira] Ímpar na última posição de lista de tamanho par (posição ímpar, não deve somar)
    r = solution([2, 4, 6, 9])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/fronteira] Ímpar na última posição de lista de tamanho ímpar (posição par, deve somar)
    r = solution([2, 4, 6, 9, 11])
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c10_r1():
    # [R1/normal] Lista com zero em posição par e ímpares em posições pares e ímpares misturadas
    r = solution([0, 1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Números negativos ímpares em posições pares
    r = solution([-3, 2, -5, 4])
    assert type(r).__name__ == 'int'
    assert r == -8


def test_c12_r1():
    # [R1/normal] Negativo ímpar em posição par somado com positivo ímpar em posição par
    r = solution([-1, 6, 7])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c13_r1():
    # [R1/normal] Todos os elementos pares: resultado 0
    r = solution([2, 4, 6, 8])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/normal] Todos os elementos ímpares em lista de tamanho par: soma apenas posições pares
    r = solution([1, 3, 5, 7])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c15_r1():
    # [R1/normal] Repetição de valores ímpares em posições pares e ímpares
    r = solution([1, 1, 1, 1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c16_r1():
    # [R1/normal] Lista maior com soma de ímpares em posições pares de índices 0,2,4,6
    r = solution([1, 2, 3, 4, 5, 6, 7, 8])
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c17_r1():
    # [R1/normal] Valores ímpares grandes (porém pequenos) em posições pares
    r = solution([99, 0, 101])
    assert type(r).__name__ == 'int'
    assert r == 200


def test_c18_r1():
    # [R1/normal] Lista com apenas zeros
    r = solution([0, 0, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/normal] Ímpar negativo único em posição par
    r = solution([-7, 2])
    assert type(r).__name__ == 'int'
    assert r == -7


def test_c20_r1():
    # [R1/invalida] Lista vazia está fora do domínio (regra exige lista não vazia); sem comportamento definido
    r = solution([])
    assert type(r).__name__ == 'int'
    assert r == 0
