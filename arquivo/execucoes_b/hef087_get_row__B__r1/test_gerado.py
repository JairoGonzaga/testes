"""Testes gerados pela condição B (agente) para hef087_get_row."""

import math

import pytest

from alvo import get_row


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: x=1 em matriz 3x6 irregular; coordenadas ordenadas por linha ascendente e, dentro da linha, por coluna descendente
    assert get_row([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 1, 6], [1, 2, 3, 4, 5, 1]], 1) == [[0, 0], [1, 4], [1, 0], [2, 5], [2, 0]]


def test_c2_r1():
    # [R1/normal] Lista vazia de entrada retorna lista vazia (exemplo da docstring)
    assert get_row([], 1) == []


def test_c3_r1():
    # [R1/normal] Linhas de tamanhos diferentes, incluindo linha vazia; coordenada de coluna correta na linha mais longa (exemplo da docstring)
    assert get_row([[], [1], [1, 2, 3]], 3) == [[2, 2]]


def test_c4_r1():
    # [R1/normal] Valor x ausente em todas as linhas retorna lista vazia
    assert get_row([[1, 2], [3, 4]], 9) == []


def test_c5_r1():
    # [R1/normal] Uma única ocorrência de x em matriz de uma linha retorna a coordenada (0, coluna)
    assert get_row([[5, 6, 7]], 6) == [[0, 1]]


def test_c6_r1():
    # [R1/normal] Ordenação de linhas ascendente: ocorrências em múltiplas linhas aparecem com a linha menor primeiro
    assert get_row([[0, 2], [2, 0], [2, 2]], 2) == [[0, 1], [1, 0], [2, 1], [2, 0]]


def test_c7_r1():
    # [R1/fronteira] Ocorrência na primeira coluna (índice 0) e na última coluna da linha são ambas incluídas com índices corretos
    assert get_row([[4, 1, 4]], 4) == [[0, 2], [0, 0]]


def test_c8_r1():
    # [R1/fronteira] Matriz com apenas listas vazias retorna lista vazia
    assert get_row([[], [], []], 1) == []


def test_c9_r1():
    # [R1/fronteira] Valor x igual a zero é encontrado corretamente
    assert get_row([[0, 1], [1, 0]], 0) == [[1, 1], [0, 0]]


def test_c10_r1():
    # [R1/fronteira] Valor x negativo é encontrado corretamente
    assert get_row([[-1, 2], [3, -1]], -1) == [[1, 1], [0, 0]]
