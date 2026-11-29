"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef152_compare."""

import math

import pytest

from alvo import compare


def test_c1_r1():
    # [R1/normal] Todos os palpites corretos, resultado deve ser zeros
    r = compare([1, 2, 3], [1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0]


def test_c2_r1():
    # [R1/normal] Exemplo 1 da docstring
    r = compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0, 0, 3, 3]


def test_c3_r1():
    # [R1/normal] Exemplo 2 da docstring
    r = compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2])
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 1, 0, 0, 6]


def test_c4_r1():
    # [R1/normal] Todos os palpites errados com diferenças distintas
    r = compare([1, 2, 3], [4, 6, 9])
    assert type(r).__name__ == 'list'
    assert r == [3, 4, 6]


def test_c5_r1():
    # [R1/normal] Palpite maior que o placar gera diferença positiva em módulo
    r = compare([2], [7])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c6_r1():
    # [R1/normal] Palpite menor que o placar gera diferença em módulo
    r = compare([7], [2])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c7_r1():
    # [R1/normal] Mistura de acertos e erros na mesma lista
    r = compare([5, 0, 3, 8], [5, 4, 3, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 4, 0, 7]


def test_c8_r1():
    # [R1/normal] Palpites negativos com placares positivos
    r = compare([3, 1], [-3, -1])
    assert type(r).__name__ == 'list'
    assert r == [6, 2]


def test_c9_r1():
    # [R1/normal] Placares negativos com palpites negativos
    r = compare([-4, -2], [-1, -5])
    assert type(r).__name__ == 'list'
    assert r == [3, 3]


def test_c10_r1():
    # [R1/normal] Placar e palpite zero coincidentes geram zero
    r = compare([0, 0], [0, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0]


def test_c11_r1():
    # [R1/fronteira] Lista de tamanho 1 com acerto
    r = compare([9], [9])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c12_r1():
    # [R1/fronteira] Lista de tamanho 1 com erro
    r = compare([9], [10])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c13_r1():
    # [R1/fronteira] Listas vazias devem resultar em lista vazia
    r = compare([], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Diferença de exatamente 1 em cada sentido
    r = compare([4, 4], [3, 5])
    assert type(r).__name__ == 'list'
    assert r == [1, 1]


def test_c15_r1():
    # [R1/fronteira] Placar zero com palpite 1 (menor diferença não nula)
    r = compare([0], [1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c16_r1():
    # [R1/fronteira] Acerto no último índice, erros nos demais
    r = compare([1, 2, 3, 4], [0, 0, 0, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 0]


def test_c17_r1():
    # [R1/fronteira] Acerto no primeiro índice, erros nos demais
    r = compare([4, 1, 2, 3], [4, 0, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 3]


def test_c18_r1():
    # [R1/normal] Lista mais longa com todos os palpites errados por 2
    r = compare([1, 2, 3, 4, 5, 6, 7, 8], [3, 4, 5, 6, 7, 8, 9, 10])
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 2, 2, 2, 2, 2]


def test_c19_r1():
    # [R1/normal] Ordem dos índices preservada no resultado
    r = compare([10, 0, 5], [0, 10, 5])
    assert type(r).__name__ == 'list'
    assert r == [10, 10, 0]


def test_c20_r1():
    # [R1/normal] Valores grandes com diferença simples
    r = compare([1000, 2000], [1002, 1990])
    assert type(r).__name__ == 'list'
    assert r == [2, 10]


def test_c21_r1():
    # [R1/invalida] Listas de tamanhos diferentes estão fora do domínio descrito
    r = compare([1, 2, 3], [1, 2])
    assert type(r).__name__ == 'list'
    assert r == [0, 0]


def test_c22_r1():
    # [R1/invalida] Entradas não-lista estão fora do domínio descrito
    r = compare((1,2), (1,2))
    assert type(r).__name__ == 'list'
    assert r == [0, 0]
