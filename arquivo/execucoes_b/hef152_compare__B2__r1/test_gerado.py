"""Testes gerados pela condição B2 (agente v2) para hef152_compare."""

import math

import pytest

from alvo import compare


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: palpites todos corretos exceto dois, diferença absoluta nos erros
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: palpites errados em vários índices, incluindo valores negativos
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


def test_c3_r1():
    # [R1/normal] Todos os palpites corretos devem produzir array só de zeros
    assert compare([1, 2, 3], [1, 2, 3]) == [0, 0, 0]


def test_c4_r1():
    # [R1/normal] Nenhum palpite correto: cada valor é a diferença absoluta
    assert compare([1, 2, 3], [4, 5, 6]) == [3, 3, 3]


def test_c5_r1():
    # [R1/normal] Palpite maior que o placar deve gerar diferença positiva (valor absoluto, não sinal)
    assert compare([2], [9]) == [7]


def test_c6_r1():
    # [R1/normal] Palpite menor que o placar deve gerar diferença positiva (valor absoluto)
    assert compare([9], [2]) == [7]


def test_c7_r1():
    # [R1/normal] Placar zero e palpite zero resultam em 0
    assert compare([0], [0]) == [0]


def test_c8_r1():
    # [R1/normal] Placar zero com palpite positivo: diferença é o próprio palpite
    assert compare([0], [5]) == [5]


def test_c9_r1():
    # [R1/normal] Placar positivo com palpite zero: diferença é o próprio placar
    assert compare([5], [0]) == [5]


def test_c10_r1():
    # [R1/normal] Placar e palpite ambos negativos com mesmo valor resultam em 0
    assert compare([-3], [-3]) == [0]


def test_c11_r1():
    # [R1/normal] Placar negativo e palpite positivo: diferença absoluta da soma dos módulos
    assert compare([-3], [4]) == [7]


def test_c12_r1():
    # [R1/normal] Placar positivo e palpite negativo: diferença absoluta
    assert compare([4], [-3]) == [7]


def test_c13_r1():
    # [R1/normal] Cada índice é avaliado independentemente, mistura de acertos e erros
    assert compare([10, 20, 30, 40], [10, 25, 30, 35]) == [0, 5, 0, 5]


def test_c14_r1():
    # [R1/normal] Entradas com um único elemento correto
    assert compare([7], [7]) == [0]


def test_c15_r1():
    # [R1/normal] Entradas com um único elemento incorreto
    assert compare([7], [10]) == [3]


def test_c16_r1():
    # [R1/fronteira] Diferença de exatamente 1 entre placar e palpite
    assert compare([5], [6]) == [1]


def test_c17_r1():
    # [R1/fronteira] Lista vazia: mesmo comprimento (zero), retorna lista vazia
    assert compare([], []) == []


def test_c18_r1():
    # [R1/fronteira] Valores grandes: diferença absoluta exata com inteiros grandes
    assert compare([1000000], [-1000000]) == [2000000]


def test_c19_r1():
    # [R1/normal] Ordem preservada: o resultado mantém o índice de cada partida
    assert compare([1, 2, 3, 4], [4, 3, 2, 1]) == [3, 1, 1, 3]


def test_c20_r1():
    # [R1/normal] Palpites todos incorretos com placares negativos em lista longa
    assert compare([-1, -2, -3, -4, -5], [0, 0, 0, 0, 0]) == [1, 2, 3, 4, 5]


def test_c21_r1():
    # [R1/invalida] Listas de comprimentos diferentes violam a pré-condição de mesmo tamanho
    with pytest.raises(IndexError):
        compare([1, 2, 3], [1, 2])
