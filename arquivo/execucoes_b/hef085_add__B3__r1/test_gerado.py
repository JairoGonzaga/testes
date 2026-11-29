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
    # [R1/normal] Lista de um único elemento: não há índice ímpar, resultado deve ser 0
    r = add([4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Dois elementos, o do índice 1 é par: deve ser somado
    r = add([1, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c4_r1():
    # [R1/normal] Dois elementos, o do índice 1 é ímpar: nada deve ser somado
    r = add([2, 3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Todos os elementos pares, mas só os de índice ímpar contam
    r = add([2, 4, 6, 8, 10])
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c6_r1():
    # [R1/normal] Todos os elementos ímpares: nenhum índice ímpar tem valor par, resultado 0
    r = add([1, 3, 5, 7, 9])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/normal] Índices ímpares com valores pares alternados com ímpares nos índices pares
    r = add([1, 2, 3, 4, 5, 6])
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c8_r1():
    # [R1/normal] Valores pares e ímpares misturados nos índices ímpares
    r = add([0, 1, 2, 3, 4, 5, 6, 7])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Zero em índice ímpar é par e deve ser somado (contribui 0)
    r = add([5, 0, 5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Números negativos pares em índice ímpar devem ser somados
    r = add([1, -2, 3, -4])
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c11_r1():
    # [R1/normal] Negativo ímpar em índice ímpar não deve ser somado
    r = add([1, -3, 2, 4])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c12_r1():
    # [R1/normal] Lista longa com pares em todos os índices ímpares
    r = add([9, 2, 9, 4, 9, 6, 9, 8, 9, 10])
    assert type(r).__name__ == 'int'
    assert r == 30


def test_c13_r1():
    # [R1/normal] Lista de tamanho três: somente o índice 1 é ímpar
    r = add([7, 8, 9])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c14_r1():
    # [R1/fronteira] Limite inferior: menor lista não vazia (um elemento) com valor par no índice 0
    r = add([2])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Fronteira entre índice ímpar e par: elemento no último índice par não deve ser somado
    r = add([2, 4, 6])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c16_r1():
    # [R1/fronteira] Valor par logo após o primeiro índice par, em índice ímpar, deve ser somado
    r = add([1, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] Lista com dois elementos ímpares: fronteira de nenhuma contribuição
    r = add([1, 1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/fronteira] Valor grande par em índice ímpar, verificando soma sem truncamento
    r = add([0, 1000])
    assert type(r).__name__ == 'int'
    assert r == 1000


def test_c19_r1():
    # [R1/fronteira] Valor ímpar grande em índice ímpar não deve contribuir
    r = add([0, 999])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/invalida] Lista vazia está fora do domínio (a docstring exige lista não vazia); comportamento não definido pelas regras
    r = add([])
    assert type(r).__name__ == 'int'
    assert r == 0
