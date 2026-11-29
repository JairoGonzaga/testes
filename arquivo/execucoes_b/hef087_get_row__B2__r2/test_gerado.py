"""Testes gerados pela condição B2 (agente v2) para hef087_get_row."""

import math

import pytest

from alvo import get_row


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: matriz 3x6 com x=1, coordenadas ordenadas por linha asc e coluna desc
    assert get_row([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 1, 6], [1, 2, 3, 4, 5, 1]], 1) == [[0, 0], [1, 4], [1, 0], [2, 5], [2, 0]]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: lista vazia retorna lista vazia
    assert get_row([], 1) == []


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: linhas vazias são ignoradas e a coordenada (2,2) é retornada
    assert get_row([[], [1], [1, 2, 3]], 3) == [[2, 2]]


def test_c4_r1():
    # [R1/normal] Valor x ausente em todas as linhas retorna lista vazia
    assert get_row([[1, 2], [3, 4]], 9) == []


def test_c5_r1():
    # [R1/normal] Uma única linha com uma única ocorrência de x
    assert get_row([[5]], 5) == [[0, 0]]


def test_c6_r1():
    # [R1/normal] Uma única linha com várias ocorrências: colunas em ordem decrescente
    assert get_row([[7, 1, 7, 1, 7]], 7) == [[0, 4], [0, 2], [0, 0]]


def test_c7_r1():
    # [R1/normal] Ocorrências em várias linhas: ordenação primária por linha ascendente
    assert get_row([[2], [2], [2]], 2) == [[0, 0], [1, 0], [2, 0]]


def test_c8_r1():
    # [R1/normal] Ordenação secundária: dentro de cada linha, colunas em ordem decrescente, linhas em ordem crescente
    assert get_row([[1, 0, 1], [0, 1, 1]], 1) == [[0, 2], [0, 0], [1, 2], [1, 1]]


def test_c9_r1():
    # [R1/normal] Todas as linhas vazias retornam lista vazia
    assert get_row([[], [], []], 1) == []


def test_c10_r1():
    # [R1/normal] Lista com uma linha vazia e outra não vazia contendo x
    assert get_row([[], [4, 4]], 4) == [[1, 1], [1, 0]]


def test_c11_r1():
    # [R1/normal] Valor x zero encontrado com coordenadas corretas
    assert get_row([[0, 1], [1, 0]], 0) == [[1, 1], [0, 0]]


def test_c12_r1():
    # [R1/normal] Valor x negativo encontrado
    assert get_row([[-3, 2], [4, -3]], -3) == [[1, 1], [0, 0]]


def test_c13_r1():
    # [R1/normal] Linhas de tamanhos diferentes com x presente em várias delas
    assert get_row([[1], [2, 1, 1, 1], [3, 1]], 1) == [[0, 0], [1, 3], [1, 2], [1, 1], [2, 1]]


def test_c14_r1():
    # [R1/fronteira] Ocorrência na primeira posição (linha 0, coluna 0) e última posição (última linha, última coluna)
    assert get_row([[9, 0], [0, 9]], 9) == [[1, 1], [0, 0]]


def test_c15_r1():
    # [R1/fronteira] Lista com uma única linha de um único elemento não correspondente a x
    assert get_row([[4]], 5) == []


def test_c16_r1():
    # [R1/fronteira] Valor x que aparece exatamente uma vez entre muitas linhas
    assert get_row([[1, 2], [3, 4], [5, 6]], 4) == [[1, 1]]


def test_c17_r1():
    # [R1/normal] Elementos de tipo diferente de x (ex.: string '1') não são considerados iguais a 1
    assert get_row([['1', 1, '1']], 1) == [[0, 1]]


def test_c18_r1():
    # [R1/normal] Ocorrências em todas as colunas de uma linha longa, ordem decrescente
    assert get_row([[3, 3, 3, 3, 3]], 3) == [[0, 4], [0, 3], [0, 2], [0, 1], [0, 0]]


def test_c19_r1():
    # [R1/normal] Mistura de linhas sem x e linhas com x: somente coordenadas válidas são retornadas
    assert get_row([[1, 2], [3, 4], [2, 2, 1]], 2) == [[2, 1], [2, 0], [0, 1]]


def test_c20_r1():
    # [R1/normal] Uma linha com x e linhas posteriores vazias
    assert get_row([[6, 6], [], []], 6) == [[0, 1], [0, 0]]


def test_c21_r1():
    # [R1/invalida] lst None não é uma lista de listas: comportamento de erro esperado ao iterar
    with pytest.raises(TypeError):
        get_row(None, 1)
