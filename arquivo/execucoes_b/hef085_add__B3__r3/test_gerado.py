"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef085_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: apenas o elemento par no índice ímpar (2) é somado
    r = add([4, 2, 6, 7])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] Lista com um único elemento (índice 0, par) não soma nada, resultado zero
    r = add([2])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Lista com dois elementos: índice 1 par é somado
    r = add([1, 4])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c4_r1():
    # [R1/normal] Elemento par em índice ímpar somado; ímpar em índice ímpar ignorado
    r = add([1, 3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Vários elementos pares em índices ímpares são todos somados
    r = add([0, 2, 0, 4, 0, 6])
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c6_r1():
    # [R1/normal] Pares em índices pares são ignorados, apenas índices ímpares contam
    r = add([2, 1, 4, 3, 6, 5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/normal] Todos os elementos ímpares: nenhum par em índice ímpar, resultado zero
    r = add([1, 3, 5, 7])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Todos os elementos pares em índices ímpares somados com lista de tamanho par
    r = add([10, 2, 20, 4])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c9_r1():
    # [R1/normal] Lista de tamanho ímpar com último índice par não contribuindo
    r = add([2, 4, 6])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c10_r1():
    # [R1/normal] Números negativos pares em índices ímpares são somados com sinal
    r = add([1, -2, 3, -4])
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c11_r1():
    # [R1/normal] Zero é par e em índice ímpar deve ser somado sem alterar o total
    r = add([5, 0, 7, 8])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c12_r1():
    # [R1/normal] Mistura de positivos e negativos pares em índices ímpares
    r = add([9, 6, 9, -8, 9, 10])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c13_r1():
    # [R1/normal] Lista com repetições de valores pares em índices ímpares
    r = add([0, 2, 0, 2, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c14_r1():
    # [R1/fronteira] Limite inferior de tamanho: lista de um elemento ímpar, sem contribuição
    r = add([3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Limite: par no índice 0 não deve contar, par no índice 1 deve contar
    r = add([8, 8])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c16_r1():
    # [R1/fronteira] Limite: ímpar no índice 1 não contribui mesmo com par ao lado
    r = add([4, 5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] Valores grandes em índice ímpar par somados corretamente
    r = add([1, 1000, 3, 2000])
    assert type(r).__name__ == 'int'
    assert r == 3000


def test_c18_r1():
    # [R1/fronteira] Lista longa com pares apenas em índices ímpares, verificando limite de iteração
    r = add([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    assert type(r).__name__ == 'int'
    assert r == 30


def test_c19_r1():
    # [R1/invalida] Lista vazia: a docstring exige lista não vazia, comportamento não definido
    r = add([])
    assert type(r).__name__ == 'int'
    assert r == 0
