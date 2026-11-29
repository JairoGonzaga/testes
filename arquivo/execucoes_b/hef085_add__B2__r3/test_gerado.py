"""Testes gerados pela condição B2 (agente v2) para hef085_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma apenas os pares em índices ímpares ([4,2,6,7] -> índice 1 é 2, par; índice 3 é 7, ímpar)
    assert add([4, 2, 6, 7]) == 2


def test_c2_r1():
    # [R1/normal] Lista com um único elemento (índice 0, par): nenhum índice ímpar, resultado 0
    assert add([2]) == 0


def test_c3_r1():
    # [R1/normal] Lista com dois elementos pares, índice ímpar 1 é par: soma o elemento do índice 1
    assert add([1, 8]) == 8


def test_c4_r1():
    # [R1/normal] Índice ímpar com valor ímpar não é somado
    assert add([1, 3]) == 0


def test_c5_r1():
    # [R1/normal] Elementos pares em índices pares são ignorados
    assert add([2, 1, 4, 3, 6]) == 0


def test_c6_r1():
    # [R1/normal] Múltiplos pares em índices ímpares são todos somados
    assert add([0, 2, 0, 4, 0, 6]) == 12


def test_c7_r1():
    # [R1/normal] Mistura de pares e ímpares em índices ímpares: soma só os pares ([5,2,7,4,9,6] -> índices ímpares 2,4,6 -> 2+4+6)
    assert add([5, 2, 7, 4, 9, 6]) == 12


def test_c8_r1():
    # [R1/normal] Valores negativos pares em índices ímpares são somados
    assert add([1, -2, 3, -4]) == -6


def test_c9_r1():
    # [R1/normal] Negativo ímpar em índice ímpar não é somado; par positivo é
    assert add([0, -3, 0, 10]) == 10


def test_c10_r1():
    # [R1/normal] Zero em índice ímpar (zero é par) é somado sem alterar o total
    assert add([9, 0, 9, 4]) == 4


def test_c11_r1():
    # [R1/normal] Todos os elementos em índices ímpares são zero: resultado 0
    assert add([7, 0, 7, 0, 7]) == 0


def test_c12_r1():
    # [R1/normal] Lista de tamanho par com último índice ímpar par
    assert add([1, 2, 3, 4]) == 6


def test_c13_r1():
    # [R1/normal] Lista de tamanho ímpar: último índice é par e não é considerado
    assert add([1, 2, 3, 4, 5]) == 6


def test_c14_r1():
    # [R1/normal] Números grandes pares em índices ímpares
    assert add([0, 1000000, 0, 2000000]) == 3000000


def test_c15_r1():
    # [R1/normal] Valor ímpar grande em índice ímpar não é somado
    assert add([0, 999999]) == 0


def test_c16_r1():
    # [R1/normal] Soma acumula pares em índices ímpares com cancelamento de negativos
    assert add([0, 5, 0, -5, 0, 2]) == -3


def test_c17_r1():
    # [R1/fronteira] Menor lista não vazia de dois elementos com índice ímpar ímpar (fronteira do índice ímpar)
    assert add([2, 1]) == 0


def test_c18_r1():
    # [R1/fronteira] Fronteira: primeiro índice ímpar (1) é par e é o único elemento somado
    assert add([3, 6, 5]) == 6


def test_c19_r1():
    # [R1/fronteira] Lista com apenas um elemento ímpar em índice par: resultado 0
    assert add([3]) == 0


def test_c20_r1():
    # [R1/invalida] Lista vazia está fora do escopo de entrada (a especificação exige lista não vazia); a função deve sinalizar erro
    with pytest.raises(ValueError):
        add([])
