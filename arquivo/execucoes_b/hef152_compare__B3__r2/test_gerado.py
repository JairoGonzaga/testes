"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef152_compare."""

import math

import pytest

from alvo import compare


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: palpites com erro misto, incluindo negativo
    r = compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0, 0, 3, 3]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: zeros e diferenças maiores
    r = compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2])
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 1, 0, 0, 6]


def test_c3_r1():
    # [R1/normal] Todos os palpites corretos devem resultar em zeros
    r = compare([1, 2, 3], [1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0]


def test_c4_r1():
    # [R1/normal] Todos os palpites errados, com diferença unitária
    r = compare([1, 2, 3], [2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 1]


def test_c5_r1():
    # [R1/normal] Palpite maior que o resultado: diferença deve ser positiva
    r = compare([5], [9])
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c6_r1():
    # [R1/normal] Palpite menor que o resultado: diferença deve ser positiva (valor absoluto)
    r = compare([9], [5])
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c7_r1():
    # [R1/normal] Mistura de acertos e erros em ordem diferente
    r = compare([10, 0, 7], [3, 0, 7])
    assert type(r).__name__ == 'list'
    assert r == [7, 0, 0]


def test_c8_r1():
    # [R1/fronteira] Listas vazias devem retornar lista vazia
    r = compare([], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c9_r1():
    # [R1/fronteira] Lista de um único elemento correto
    r = compare([4], [4])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c10_r1():
    # [R1/fronteira] Lista de um único elemento errado
    r = compare([4], [0])
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c11_r1():
    # [R1/fronteira] Score zero e palpite zero: acerto no limite inferior
    r = compare([0], [0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c12_r1():
    # [R1/fronteira] Score zero e palpite 1: diferença mínima não nula
    r = compare([0], [1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c13_r1():
    # [R1/fronteira] Score 1 e palpite 0: diferença mínima não nula no outro sentido
    r = compare([1], [0])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c14_r1():
    # [R1/fronteira] Palpite negativo com score zero
    r = compare([0], [-1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c15_r1():
    # [R1/fronteira] Score negativo com palpite zero
    r = compare([-3], [0])
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c16_r1():
    # [R1/fronteira] Score e palpite negativos iguais: acerto
    r = compare([-2], [-2])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c17_r1():
    # [R1/fronteira] Score e palpite negativos diferentes: valor absoluto da diferença
    r = compare([-2], [-5])
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c18_r1():
    # [R1/normal] Preserva a posição: o resultado de cada índice corresponde ao mesmo índice
    r = compare([1, 2, 3, 4], [4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [3, 1, 1, 3]


def test_c19_r1():
    # [R1/normal] Listas de comprimento maior com diferenças variadas
    r = compare([2, 4, 6, 8, 10], [1, 4, 9, 8, 0])
    assert type(r).__name__ == 'list'
    assert r == [1, 0, 3, 0, 10]


def test_c20_r1():
    # [R1/invalida] Listas de comprimentos diferentes: fora do domínio, sem regra definida
    r = compare([1, 2, 3], [1, 2])
    assert type(r).__name__ == 'list'
    assert r == [0, 0]
