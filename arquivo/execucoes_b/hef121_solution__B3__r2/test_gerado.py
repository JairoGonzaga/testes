"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef121_solution."""

import math

import pytest

from alvo import solution


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: elementos ímpares em posições pares (índices 0 e 2) somam 5+7=12
    r = solution([5, 8, 7, 1])
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos ímpares, índices pares 0,2,4 somam 3+3+3=9
    r = solution([3, 3, 3, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: índices pares 30 e 24 são pares, nenhum ímpar em posição par, resultado 0
    r = solution([30, 13, 24, 321])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento ímpar (posição 0, par) deve ser somado
    r = solution([7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento par deve resultar em 0
    r = solution([4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/fronteira] Lista de dois elementos: apenas o índice 0 é posição par; ímpar no índice 1 não deve contar
    r = solution([2, 9])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/fronteira] Lista de dois elementos com ímpar no índice 0 (posição par) deve ser somado
    r = solution([9, 2])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c8_r1():
    # [R1/normal] Ímpares apenas em posições ímpares (índices 1 e 3) não devem ser somados
    r = solution([2, 5, 4, 7])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Ímpar em posição par (índice 2) entre pares; deve ser somado
    r = solution([2, 4, 3, 6])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c10_r1():
    # [R1/normal] Mistura de ímpares em posições pares e ímpares: só os pares-posicionados contam
    r = solution([1, 2, 3, 4, 5, 6])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c11_r1():
    # [R1/normal] Números negativos ímpares em posições pares devem ser somados com o sinal
    r = solution([-3, 2, -5, 4])
    assert type(r).__name__ == 'int'
    assert r == -8


def test_c12_r1():
    # [R1/normal] Zero em posição par não é ímpar e não contribui; ímpar em posição par contribui
    r = solution([0, 1, 0, 3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] Ímpar negativo único em posição 0 resulta no próprio valor negativo
    r = solution([-1])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c14_r1():
    # [R1/fronteira] Lista de três elementos com ímpares nas posições 0 e 2 e par no meio
    r = solution([1, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c15_r1():
    # [R1/fronteira] Lista de comprimento par (4) com todos ímpares: somente índices 0 e 2 contam
    r = solution([1, 1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c16_r1():
    # [R1/normal] Todos os elementos pares: resultado deve ser 0
    r = solution([2, 4, 6, 8])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] Valores ímpares grandes em posições pares devem ser somados corretamente
    r = solution([101, 2, 203])
    assert type(r).__name__ == 'int'
    assert r == 304


def test_c18_r1():
    # [R1/normal] Ímpar em posição par no início e no fim, com ímpares em posições ímpares no meio
    r = solution([5, 9, 7, 9, 3])
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c19_r1():
    # [R1/fronteira] Lista de comprimento 5 com apenas o último índice (4, par) ímpar
    r = solution([2, 2, 2, 2, 9])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c20_r1():
    # [R1/normal] Soma que resulta em zero por cancelamento de ímpares negativos e positivos em posições pares
    r = solution([3, 0, -3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/invalida] Lista vazia está fora do domínio (lista não vazia); as regras não definem o resultado
    r = solution([])
    assert type(r).__name__ == 'int'
    assert r == 0
