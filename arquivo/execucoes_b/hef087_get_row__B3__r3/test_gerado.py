"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef087_get_row."""

import math

import pytest

from alvo import get_row


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com valor presente em varias linhas, ordenacao por linha ascendente e coluna descendente
    r = get_row([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 1, 6], [1, 2, 3, 4, 5, 1]], 1)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_c2_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    r = get_row([], 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com linhas de tamanhos diferentes, linha vazia e valor presente so na ultima linha
    r = get_row([[], [1], [1, 2, 3]], 3)
    assert type(r).__name__ == 'list'
    assert r == [(2, 2)]


def test_c4_r1():
    # [R1/normal] Valor que nao existe na lista retorna lista vazia
    r = get_row([[1, 2], [3, 4]], 9)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/normal] Valor presente em uma unica linha com uma unica ocorrencia
    r = get_row([[5, 6], [7, 8]], 6)
    assert type(r).__name__ == 'list'
    assert r == [(0, 1)]


def test_c6_r1():
    # [R1/normal] Valor presente em varias ocorrencias na mesma linha, ordem de colunas descendente
    r = get_row([[2, 2, 2]], 2)
    assert type(r).__name__ == 'list'
    assert r == [(0, 2), (0, 1), (0, 0)]


def test_c7_r1():
    # [R1/normal] Ordenacao ascendente por linha com ocorrencias em linhas nao consecutivas
    r = get_row([[1], [0], [1], [0], [1]], 1)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (2, 0), (4, 0)]


def test_c8_r1():
    # [R1/normal] Coordenadas sao (linha, coluna) iniciando em 0
    r = get_row([[0, 0], [0, 9]], 9)
    assert type(r).__name__ == 'list'
    assert r == [(1, 1)]


def test_c9_r1():
    # [R1/normal] Todas as linhas vazias retornam lista vazia
    r = get_row([[], [], []], 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c10_r1():
    # [R1/normal] Uma unica linha com valor em varias colunas, ordenacao por coluna descendente
    r = get_row([[4, 1, 4, 1, 4]], 4)
    assert type(r).__name__ == 'list'
    assert r == [(0, 4), (0, 2), (0, 0)]


def test_c11_r1():
    # [R1/normal] Valor zero e valores negativos sao tratados como inteiros comuns
    r = get_row([[0, -1], [-1, 0]], 0)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 1)]


def test_c12_r1():
    # [R1/normal] Valor negativo localizado em linhas distintas
    r = get_row([[-3, 2], [1, -3]], -3)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 1)]


def test_c13_r1():
    # [R1/fronteira] Valor na primeira posicao da primeira linha (coordenada (0,0))
    r = get_row([[7, 1], [2, 3]], 7)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0)]


def test_c14_r1():
    # [R1/fronteira] Valor na ultima posicao da ultima linha
    r = get_row([[1, 2], [3, 4]], 4)
    assert type(r).__name__ == 'list'
    assert r == [(1, 1)]


def test_c15_r1():
    # [R1/fronteira] Lista com uma unica linha contendo um unico elemento que e o valor procurado
    r = get_row([[8]], 8)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0)]


def test_c16_r1():
    # [R1/fronteira] Lista com uma unica linha contendo um unico elemento diferente do valor procurado
    r = get_row([[8]], 3)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c17_r1():
    # [R1/fronteira] Lista com uma linha vazia e uma linha com elemento que e o valor procurado
    r = get_row([[], [5]], 5)
    assert type(r).__name__ == 'list'
    assert r == [(1, 0)]


def test_c18_r1():
    # [R1/fronteira] Valor presente em colunas de indice 0 e 1 na mesma linha, testa limite inferior da ordenacao descendente
    r = get_row([[3, 3]], 3)
    assert type(r).__name__ == 'list'
    assert r == [(0, 1), (0, 0)]


def test_c19_r1():
    # [R1/invalida] Entrada com lista de linhas e valor x do tipo string nao casa com inteiros da lista
    r = get_row([[1, 2], [3, 4]], '1')
    assert type(r).__name__ == 'list'
    assert r == []
