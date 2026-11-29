"""Testes gerados pela condição B (agente) para hef085_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma dos elementos pares em índices ímpares ([4,2,6,7] -> índice 1 é 2, par; índice 3 é 7, ímpar), resultado 2
    assert add([4, 2, 6, 7]) == 2


def test_c2_r1():
    # [R1/normal] Lista de um único elemento: não há índice ímpar, soma deve ser 0
    assert add([4]) == 0


def test_c3_r1():
    # [R1/normal] Lista com dois elementos pares: apenas o índice 1 é ímpar, valor par é somado
    assert add([1, 8]) == 8


def test_c4_r1():
    # [R1/normal] Elementos pares em índices ímpares são somados: índices 1, 3 e 5 com valores pares 2, 4 e 6 resultam em 12
    assert add([1, 2, 3, 4, 5, 6]) == 12


def test_c5_r1():
    # [R1/normal] Elementos ímpares em índices ímpares não são somados: todos os valores nos índices ímpares são ímpares, resultado 0
    assert add([2, 1, 4, 3, 6, 5]) == 0


def test_c6_r1():
    # [R1/normal] Elementos pares em índices pares não são somados, mesmo sendo pares
    assert add([2, 3, 4, 5, 6]) == 0


def test_c7_r1():
    # [R1/fronteira] Zero é par: contribui com 0 para a soma quando está em índice ímpar, resultado 0
    assert add([5, 0]) == 0


def test_c8_r1():
    # [R1/fronteira] Números negativos pares em índices ímpares são somados com seu sinal
    assert add([1, -4, 3, -6]) == -10


def test_c9_r1():
    # [R1/fronteira] Mistura de positivos e negativos pares em índices ímpares: 10 + (-2) = 8
    assert add([0, 10, 0, -2]) == 8


def test_c10_r1():
    # [R1/fronteira] Lista com índice ímpar final: último índice ímpar par é somado (índices 1 e 3 em lista de tamanho 4)
    assert add([9, 2, 9, 2]) == 4
