"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef087_get_row."""

import math

import pytest

from alvo import get_row


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com valor presente em várias linhas e colunas variadas
    r = get_row([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 1, 6], [1, 2, 3, 4, 5, 1]], 1)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_c2_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    r = get_row([], 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com linhas de tamanhos diferentes e valor único
    r = get_row([[], [1], [1, 2, 3]], 3)
    assert type(r).__name__ == 'list'
    assert r == [(2, 2)]


def test_c4_r1():
    # [R1/normal] Valor ausente em todas as linhas retorna lista vazia
    r = get_row([[1, 2], [3, 4]], 9)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/normal] Valor presente em apenas uma linha, uma coluna
    r = get_row([[0, 5], [6, 7]], 5)
    assert type(r).__name__ == 'list'
    assert r == [(0, 1)]


def test_c6_r1():
    # [R1/normal] Ordenação de linhas ascendente com ocorrências em linhas distintas
    r = get_row([[2], [1, 2], [0, 2]], 2)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 1), (2, 1)]


def test_c7_r1():
    # [R1/normal] Colunas dentro da mesma linha em ordem decrescente
    r = get_row([[7, 7, 7]], 7)
    assert type(r).__name__ == 'list'
    assert r == [(0, 2), (0, 1), (0, 0)]


def test_c8_r1():
    # [R1/normal] Linha intermediária sem ocorrências é omitida
    r = get_row([[4], [9, 9], [4]], 4)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (2, 0)]


def test_c9_r1():
    # [R1/normal] Lista com uma única linha contendo o valor em várias posições
    r = get_row([[3, 1, 3, 2, 3]], 3)
    assert type(r).__name__ == 'list'
    assert r == [(0, 4), (0, 2), (0, 0)]


def test_c10_r1():
    # [R1/normal] Valor zero encontrado nas posições corretas
    r = get_row([[0, 1], [2, 0]], 0)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 1)]


def test_c11_r1():
    # [R1/normal] Valor negativo encontrado
    r = get_row([[-1, 2], [3, -1]], -1)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 1)]


def test_c12_r1():
    # [R1/normal] Todas as linhas vazias retornam lista vazia
    r = get_row([[], [], []], 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Valor na primeira posição da primeira linha (limite inferior de índice)
    r = get_row([[5, 1], [2]], 5)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0)]


def test_c14_r1():
    # [R1/fronteira] Valor na última posição da última linha (limite superior de índice)
    r = get_row([[1], [2, 3]], 3)
    assert type(r).__name__ == 'list'
    assert r == [(1, 1)]


def test_c15_r1():
    # [R1/fronteira] Lista com uma única linha vazia
    r = get_row([[]], 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c16_r1():
    # [R1/fronteira] Lista com uma única célula igual ao valor
    r = get_row([[1]], 1)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0)]


def test_c17_r1():
    # [R1/fronteira] Lista com uma única célula diferente do valor
    r = get_row([[2]], 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/fronteira] Valor presente na última coluna de uma linha longa e não na primeira
    r = get_row([[0, 0, 0, 8]], 8)
    assert type(r).__name__ == 'list'
    assert r == [(0, 3)]


def test_c21_r1():
    # [R1/normal] Valor string não é inteiro, mas a igualdade deve ser testada apenas com inteiros; caso com inteiro grande
    r = get_row([[1000000, 2], [1000000]], 1000000)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 0)]


def test_c22_r1():
    # [R1/normal] Matriz 3x3 com valor em diagonal
    r = get_row([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 1)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 1), (2, 2)]
