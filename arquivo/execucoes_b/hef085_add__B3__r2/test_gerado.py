"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef085_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: apenas o índice ímpar 1 (valor 2) é par
    r = add([4, 2, 6, 7])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] Lista de um único elemento: não há índice ímpar
    r = add([4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Lista de dois elementos pares; apenas o do índice 1 deve ser somado
    r = add([3, 8])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c4_r1():
    # [R1/normal] Índices ímpares todos ímpares: nenhum elemento par deve ser somado
    r = add([2, 1, 4, 3, 6, 5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Índices ímpares todos pares: todos são somados
    r = add([1, 2, 3, 4, 5, 6])
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c6_r1():
    # [R1/normal] Pares em índices pares devem ser ignorados mesmo se houver ímpares em índices ímpares
    r = add([2, 3, 4, 5, 6, 7])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/normal] Lista com apenas dois elementos ímpares
    r = add([1, 3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Números negativos pares em índices ímpares devem ser somados
    r = add([1, -2, 3, -4])
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c9_r1():
    # [R1/normal] Zero é par e está em índice ímpar, deve ser somado (resultado 0)
    r = add([5, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Zero em índice ímpar combinado com outro par ímpar
    r = add([1, 0, 1, 6])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c11_r1():
    # [R1/normal] Lista de tamanho 3 com elemento par no índice 1
    r = add([9, 10, 11])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c12_r1():
    # [R1/normal] Lista de tamanho 5 com pares em índices ímpares 1 e 3
    r = add([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c13_r1():
    # [R1/normal] Elementos repetidos pares em índices ímpares devem ser somados cada um
    r = add([0, 4, 0, 4])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c14_r1():
    # [R1/fronteira] Limite inferior: lista com um único elemento par (índice 0, não ímpar)
    r = add([2])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Limite: lista com dois elementos onde o índice ímpar é o último
    r = add([7, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c16_r1():
    # [R1/fronteira] Limite: lista com dois elementos onde o índice 0 é par e o índice 1 é ímpar
    r = add([2, 7])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] Limite: lista de tamanho par onde o último índice (ímpar) contém par
    r = add([1, 1, 1, 8])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c18_r1():
    # [R1/fronteira] Limite: lista de tamanho ímpar onde o último índice (par) contém par, que não deve ser somado
    r = add([1, 1, 8])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/fronteira] Limite de magnitude: grandes inteiros pares em índices ímpares
    r = add([0, 1000000, 0, 2000000])
    assert type(r).__name__ == 'int'
    assert r == 3000000


def test_c20_r1():
    # [R1/invalida] Entrada inválida: lista vazia (a regra exige lista não vazia; comportamento não definido, apenas registrado)
    r = add([])
    assert type(r).__name__ == 'int'
    assert r == 0
