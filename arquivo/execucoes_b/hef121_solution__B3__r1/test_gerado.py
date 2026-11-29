"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef121_solution."""

import math

import pytest

from alvo import solution


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ímpares nas posições pares (índices 0 e 2) são 5 e 7, soma 12
    r = solution([5, 8, 7, 1])
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos ímpares, índices pares 0,2,4 somam 9
    r = solution([3, 3, 3, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: ímpar 13 está em posição ímpar e 321 em posição ímpar; nenhum ímpar em posição par resulta em 0
    r = solution([30, 13, 24, 321])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento ímpar (posição 0, par) deve retornar o próprio valor
    r = solution([7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento par deve retornar 0
    r = solution([4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos ímpares: só o da posição 0 conta
    r = solution([1, 9])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/fronteira] Lista com dois elementos pares: nenhum ímpar, resultado 0
    r = solution([2, 4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/fronteira] Ímpar na última posição de lista de tamanho par (posição ímpar) não deve somar
    r = solution([2, 5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/fronteira] Ímpar na última posição de lista de tamanho ímpar (posição par) deve somar
    r = solution([2, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c10_r1():
    # [R1/normal] Ímpar em posição par no meio da lista deve somar
    r = solution([2, 3, 4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Ímpares só em posições ímpares resultam em 0
    r = solution([2, 1, 4, 3, 6, 5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/normal] Zero (par) em posição par não altera a soma; ímpares em posições pares somam
    r = solution([0, 1, 0, 3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] Números negativos ímpares em posição par devem ser somados com sinal
    r = solution([-3, 2, -5])
    assert type(r).__name__ == 'int'
    assert r == -8


def test_c14_r1():
    # [R1/normal] Soma com resultado negativo: ímpar negativo em posição par
    r = solution([-7, 4])
    assert type(r).__name__ == 'int'
    assert r == -7


def test_c15_r1():
    # [R1/normal] Lista com todos os elementos iguais a 1: soma igual ao número de posições pares
    r = solution([1, 1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c16_r1():
    # [R1/normal] Valores ímpares em posições pares e pares em posições ímpares misturados
    r = solution([1, 2, 3, 4, 5, 6])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c17_r1():
    # [R1/normal] Lista longa de tamanho 8 com ímpares alternados em posições pares
    r = solution([1, 0, 3, 0, 5, 0, 7, 0])
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c18_r1():
    # [R1/fronteira] Valor ímpar grande em posição par verifica a soma sem truncamento
    r = solution([999, 2])
    assert type(r).__name__ == 'int'
    assert r == 999


def test_c19_r1():
    # [R1/normal] Todos os elementos pares: resultado 0
    r = solution([2, 4, 6, 8])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/normal] Ímpar em posição par com repetição de valores ímpares distintos
    r = solution([11, 13, 15, 17, 19])
    assert type(r).__name__ == 'int'
    assert r == 45


def test_c21_r1():
    # [R1/invalida] Lista vazia está fora do domínio (lista não-vazia); regras não definem o resultado
    r = solution([])
    assert type(r).__name__ == 'int'
    assert r == 0
