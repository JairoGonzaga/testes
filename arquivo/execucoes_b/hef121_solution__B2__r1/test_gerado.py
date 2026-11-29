"""Testes gerados pela condição B2 (agente v2) para hef121_solution."""

import math

import pytest

from alvo import solution


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: elementos ímpares em posições pares (índices 0 e 2) são 5 e 7, soma 12
    assert solution([5, 8, 7, 1]) == 12


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos ímpares, posições pares 0,2,4 somam 3+3+3
    assert solution([3, 3, 3, 3, 3]) == 9


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: posição 0 é par mas 30 é par; posição 2 é 24 (par); nenhum ímpar em posição par, retorno 0
    assert solution([30, 13, 24, 321]) == 0


def test_c4_r1():
    # [R1/fronteira] Lista de um único elemento ímpar, na posição 0 (par), deve ser somado
    assert solution([7]) == 7


def test_c5_r1():
    # [R1/fronteira] Lista de um único elemento par, na posição 0, não é somado
    assert solution([8]) == 0


def test_c6_r1():
    # [R1/fronteira] Lista de dois elementos ímpares: só a posição 0 é par, soma apenas o primeiro
    assert solution([1, 9]) == 1


def test_c7_r1():
    # [R1/fronteira] Lista de dois elementos: ímpar na posição 1 (ímpar) não entra
    assert solution([2, 5]) == 0


def test_c8_r1():
    # [R1/normal] Somente elementos pares: nenhum ímpar, resultado zero
    assert solution([2, 4, 6, 8]) == 0


def test_c9_r1():
    # [R1/normal] Somente elementos ímpares com lista de tamanho par: soma das posições 0 e 2
    assert solution([1, 3, 5, 7]) == 6


def test_c10_r1():
    # [R1/normal] Ímpar em posição par no início e no fim, pares no meio
    assert solution([11, 2, 4, 6, 13]) == 24


def test_c11_r1():
    # [R1/normal] Ímpares apenas em posições ímpares não contam
    assert solution([2, 3, 4, 5, 6, 7]) == 0


def test_c12_r1():
    # [R1/normal] Mistura: ímpares nas posições pares 0, 2, 4 somam 1+5+9
    assert solution([1, 2, 5, 4, 9, 6]) == 15


def test_c13_r1():
    # [R1/normal] Números negativos ímpares em posição par são somados com sinal
    assert solution([-3, 4, -5]) == -8


def test_c14_r1():
    # [R1/normal] Zero em posição par não altera a soma; ímpar em posição par é somado
    assert solution([0, 2, 9]) == 9


def test_c15_r1():
    # [R1/normal] Valores grandes ímpares em posições pares
    assert solution([1001, 0, 999]) == 2000


def test_c16_r1():
    # [R1/normal] Lista de tamanho par com ímpar apenas na última posição ímpar (não soma)
    assert solution([2, 2, 2, 9]) == 0


def test_c17_r1():
    # [R1/normal] Lista longa alternando par/ímpar começando por par: ímpares em posições ímpares, retorno 0
    assert solution([2, 1, 4, 3, 6, 5, 8, 7]) == 0


def test_c18_r1():
    # [R1/normal] Lista longa alternando começando por ímpar: soma dos ímpares nas posições pares
    assert solution([1, 2, 3, 4, 5, 6, 7, 8]) == 16


def test_c19_r1():
    # [R1/normal] Todos os elementos ímpares com mais de dois valores em posições pares, incluindo repetidos
    assert solution([7, 7, 7, 7, 7, 7]) == 21


def test_c20_r1():
    # [R1/normal] Lista com elementos ímpares apenas nas posições pares de uma lista de tamanho ímpar grande
    assert solution([1, 0, 1, 0, 1, 0, 1]) == 4


def test_c21_r1():
    # [R1/normal] Valor zero em todas as posições retorna zero
    assert solution([0, 0, 0]) == 0
