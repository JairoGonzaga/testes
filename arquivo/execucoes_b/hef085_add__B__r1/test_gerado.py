"""Testes gerados pela condição B (agente) para hef085_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: apenas o elemento par no índice ímpar (2) é somado; 4 está no índice 0 e 6 no índice 2, ambos pares e em índices pares, logo ignorados
    assert add([4, 2, 6, 7]) == 2


def test_c2_r1():
    # [R1/normal] Lista com um único elemento (índice 0, que é par): nenhum elemento está em índice ímpar, portanto o resultado é 0
    assert add([8]) == 0


def test_c3_r1():
    # [R1/normal] Todos os elementos em índices ímpares são pares e devem ser somados
    assert add([1, 2, 3, 4, 5, 6]) == 12


def test_c4_r1():
    # [R1/normal] Elementos em índices ímpares ímpares são ignorados mesmo quando há pares em índices pares
    assert add([2, 3, 4, 5, 6, 7]) == 0


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos: apenas o índice 1 é ímpar; se for par ele é somado
    assert add([3, 10]) == 10


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos onde o índice 1 é ímpar e ímpar, resultado 0
    assert add([10, 3]) == 0


def test_c7_r1():
    # [R1/fronteira] Zero é par: no índice ímpar deve ser somado (resultado 0, verificando que não causa erro)
    assert add([5, 0, 7, 0]) == 0


def test_c8_r1():
    # [R1/normal] Números negativos pares em índices ímpares são somados com seu sinal
    assert add([1, -2, 3, -4, 5]) == -6


def test_c9_r1():
    # [R1/normal] Mistura de pares e ímpares em índices ímpares; somente os pares nesses índices contam
    assert add([9, 1, 9, 2, 9, 3, 9, 4]) == 6


def test_c10_r1():
    # [R1/normal] Lista com repetição de valores pares em índices ímpares é somada corretamente
    assert add([0, 4, 0, 4, 0, 4]) == 12
