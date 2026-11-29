"""Testes gerados pela condição B (agente) para hef087_get_row."""

import math

import pytest

from alvo import get_row


def test_c1_r1():
    # [R1/normal] Exemplo principal da docstring: x=1 em matriz irregular, coordenadas ordenadas por linha ascendente e colunas descendente dentro de cada linha
    assert get_row([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 1, 6], [1, 2, 3, 4, 5, 1]], 1) == [[0, 0], [1, 4], [1, 0], [2, 5], [2, 0]]


def test_c2_r1():
    # [R1/normal] Lista vazia de entrada retorna lista vazia
    assert get_row([], 1) == []


def test_c3_r1():
    # [R1/normal] Linhas vazias e linhas de tamanhos diferentes; coordenadas corretas com índice de coluna da linha correspondente
    assert get_row([[], [1], [1, 2, 3]], 3) == [[2, 2]]


def test_c4_r1():
    # [R1/normal] Valor x ausente em todas as linhas retorna lista vazia
    assert get_row([[1, 2], [3, 4]], 9) == []


def test_c5_r1():
    # [R1/normal] Ordenação das linhas em ordem ascendente mesmo quando x aparece em linhas não consecutivas
    assert get_row([[5], [2], [5]], 5) == [[0, 0], [2, 0]]


def test_c6_r1():
    # [R1/normal] Dentro de uma mesma linha, as colunas são ordenadas em ordem decrescente
    assert get_row([[7, 7, 7]], 7) == [[0, 2], [0, 1], [0, 0]]


def test_c7_r1():
    # [R1/fronteira] Lista com uma única linha contendo um único elemento igual a x
    assert get_row([[4]], 4) == [[0, 0]]


def test_c8_r1():
    # [R1/fronteira] Lista com apenas linhas vazias não contém x e retorna lista vazia
    assert get_row([[], [], []], 1) == []


def test_c9_r1():
    # [R1/fronteira] Valor x igual a zero é encontrado corretamente
    assert get_row([[0, 1], [1, 0]], 0) == [[0, 0], [1, 1]]
