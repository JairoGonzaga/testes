"""Testes gerados pela condição B (agente) para hef085_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: apenas o elemento par em índice ímpar (2) é somado; 4 está em índice par e 6 em índice par, 7 é ímpar
    assert add([4, 2, 6, 7]) == 2


def test_c2_r1():
    # [R1/normal] Nenhum elemento par em índice ímpar: retorna 0
    assert add([1, 3, 5, 7]) == 0


def test_c3_r1():
    # [R1/normal] Todos os elementos em índices ímpares são pares; soma dos pares nos índices ímpares (2+4+6=12)
    assert add([1, 2, 3, 4, 5, 6, 7]) == 12


def test_c4_r1():
    # [R1/normal] Pares em índices pares devem ser ignorados mesmo com valores grandes; apenas o índice ímpar 1 (valor 10) conta
    assert add([2, 10, 4, 3]) == 10


def test_c5_r1():
    # [R1/normal] Negativos pares em índices ímpares são somados (-2 + -4 = -6)
    assert add([1, -2, 3, -4]) == -6


def test_c6_r1():
    # [R1/fronteira] Lista com um único elemento (índice 0, par): não há índice ímpar, retorna 0
    assert add([2]) == 0


def test_c7_r1():
    # [R1/fronteira] Lista com dois elementos: apenas o índice 1 é ímpar; valor par é somado
    assert add([5, 8]) == 8


def test_c8_r1():
    # [R1/fronteira] Lista com dois elementos, índice ímpar com valor ímpar: retorna 0
    assert add([8, 5]) == 0


def test_c9_r1():
    # [R1/fronteira] Zero é par e está em índice ímpar: deve ser somado sem alterar o total (retorno 0)
    assert add([1, 0, 1, 0]) == 0


def test_c10_r1():
    # [R1/fronteira] Lista com elementos repetidos pares em índices ímpares: cada ocorrência é somada (4+4=8)
    assert add([9, 4, 9, 4]) == 8
