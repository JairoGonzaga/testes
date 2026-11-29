"""Testes gerados pela condição B2 (agente v2) para hef085_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: pares em índices ímpares ([4,2,6,7]) -> apenas 2 (índice 1)
    assert add([4, 2, 6, 7]) == 2


def test_c2_r1():
    # [R1/normal] Lista com um único elemento (índice 0, par): nenhum índice ímpar -> 0
    assert add([2]) == 0


def test_c3_r1():
    # [R1/fronteira] Lista de dois elementos com par no índice ímpar -> soma só do índice 1
    assert add([1, 2]) == 2


def test_c4_r1():
    # [R1/fronteira] Lista de dois elementos com ímpar no índice ímpar -> 0
    assert add([2, 3]) == 0


def test_c5_r1():
    # [R1/normal] Todos os elementos em índices ímpares são pares -> soma de todos os índices ímpares
    assert add([1, 2, 3, 4, 5, 6]) == 12


def test_c6_r1():
    # [R1/normal] Nenhum elemento em índice ímpar é par -> 0
    assert add([2, 1, 4, 3, 6, 5]) == 0


def test_c7_r1():
    # [R1/normal] Elementos pares em índices pares devem ser ignorados
    assert add([2, 3, 4, 5, 6, 7]) == 0


def test_c8_r1():
    # [R1/normal] Mistura: índices ímpares pares 2 e 6 somam 8; índices pares ignorados
    assert add([10, 2, 9, 6, 7, 5]) == 8


def test_c9_r1():
    # [R1/normal] Zero em índice ímpar é par e deve ser somado (sem efeito na soma)
    assert add([1, 0, 1, 4]) == 4


def test_c10_r1():
    # [R1/normal] Números negativos pares em índices ímpares devem ser somados
    assert add([1, -2, 3, -4, 5, -6]) == -12


def test_c11_r1():
    # [R1/normal] Negativos ímpares em índices ímpares não contam; pares positivos contam
    assert add([0, -3, 0, 8, 0, -7]) == 8


def test_c12_r1():
    # [R1/normal] Soma resultando em zero com pares positivo e negativo em índices ímpares
    assert add([0, 4, 0, -4]) == 0


def test_c13_r1():
    # [R1/normal] Lista de vários pares em índices ímpares com ímpares intercalados
    assert add([5, 8, 7, 10, 9, 12, 11, 14]) == 44


def test_c14_r1():
    # [R1/normal] Valores grandes pares em índices ímpares
    assert add([0, 1000, 0, 2000]) == 3000


def test_c15_r1():
    # [R1/fronteira] Lista não vazia com índice ímpar mínimo (índice 1) como único par
    assert add([3, 4, 5]) == 4


def test_c16_r1():
    # [R1/normal] Todos os elementos ímpares -> 0
    assert add([1, 3, 5, 7, 9]) == 0


def test_c17_r1():
    # [R1/normal] Lista de comprimento ímpar: último índice é par e é ignorado
    assert add([1, 2, 3, 4, 6]) == 6


def test_c18_r1():
    # [R1/normal] Lista de comprimento par com pares em todos os índices ímpares e ímpares nos pares
    assert add([1, 4, 3, 8]) == 12


def test_c19_r1():
    # [R1/normal] Pares repetidos em índices ímpares são somados individualmente
    assert add([0, 2, 0, 2, 0, 2]) == 6


def test_c20_r1():
    # [R1/normal] Lista longa com padrão alternado (índices ímpares pares 2,4,6,8,10)
    assert add([1, 2, 1, 4, 1, 6, 1, 8, 1, 10]) == 30


def test_c21_r1():
    # [R1/invalida] Lista vazia viola a pré-condição de lista não vazia
    with pytest.raises(Exception):
        add([])
