"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef152_compare."""

import math

import pytest

from alvo import compare


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: palpites com erro apenas nos dois últimos jogos
    r = compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0, 0, 3, 3]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: vários erros com palpites negativos e zeros
    r = compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2])
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 1, 0, 0, 6]


def test_c3_r1():
    # [R1/normal] Todos os palpites corretos devem resultar em lista de zeros
    r = compare([3, 7, 9], [3, 7, 9])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0]


def test_c4_r1():
    # [R1/normal] Todos os palpites errados, com diferença positiva simples
    r = compare([1, 2, 3], [4, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 3]


def test_c5_r1():
    # [R1/normal] Palpite maior que o resultado: diferença deve ser absoluta
    r = compare([5], [9])
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c6_r1():
    # [R1/normal] Palpite menor que o resultado: diferença deve ser absoluta
    r = compare([9], [5])
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c7_r1():
    # [R1/normal] Mistura de acertos e erros em posições alternadas
    r = compare([2, 4, 6, 8], [2, 3, 6, 10])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 0, 2]


def test_c8_r1():
    # [R1/normal] Palpites negativos contra resultados positivos
    r = compare([3, 4], [-3, -4])
    assert type(r).__name__ == 'list'
    assert r == [6, 8]


def test_c9_r1():
    # [R1/normal] Resultados negativos com palpites positivos
    r = compare([-5, -2], [5, 2])
    assert type(r).__name__ == 'list'
    assert r == [10, 4]


def test_c10_r1():
    # [R1/normal] Resultado e palpite ambos negativos, com diferença não nula
    r = compare([-3], [-7])
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c11_r1():
    # [R1/fronteira] Lista com um único jogo acertado (menor tamanho válido)
    r = compare([10], [10])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c12_r1():
    # [R1/fronteira] Lista com um único jogo errado (menor tamanho válido)
    r = compare([10], [8])
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c13_r1():
    # [R1/fronteira] Listas vazias: resultado deve ser lista vazia
    r = compare([], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Zero como resultado e palpite zero: acerto
    r = compare([0], [0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c15_r1():
    # [R1/fronteira] Zero como resultado com palpite 1: diferença 1
    r = compare([0], [1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c16_r1():
    # [R1/fronteira] Diferença de exatamente 1 em cada sentido
    r = compare([4, 4], [5, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 1]


def test_c17_r1():
    # [R1/fronteira] Palpites com grandes diferenças para valores pequenos
    r = compare([1, 1], [100, -100])
    assert type(r).__name__ == 'list'
    assert r == [99, 101]


def test_c18_r1():
    # [R1/fronteira] Ordem preservada: primeiro acerto, depois erro, depois acerto
    r = compare([1, 2, 3], [1, 5, 3])
    assert type(r).__name__ == 'list'
    assert r == [0, 3, 0]


def test_c19_r1():
    # [R1/fronteira] Erro só no primeiro índice da lista
    r = compare([7, 8, 9], [2, 8, 9])
    assert type(r).__name__ == 'list'
    assert r == [5, 0, 0]


def test_c20_r1():
    # [R1/fronteira] Erro só no último índice da lista
    r = compare([7, 8, 9], [7, 8, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 9]


def test_c21_r1():
    # [R1/invalida] Listas de tamanhos diferentes: fora do domínio, sem comportamento definido nas regras
    r = compare([1, 2, 3], [1, 2])
    assert type(r).__name__ == 'list'
    assert r == [0, 0]
