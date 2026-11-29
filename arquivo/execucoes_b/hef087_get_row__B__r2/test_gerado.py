"""Testes gerados pela condição B (agente) para hef087_get_row."""

import math

import pytest

from alvo import get_row


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: x=1 em matriz irregular; coordenadas ordenadas por linha ascendente e, dentro de cada linha, por coluna descendente
    assert get_row([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 1, 6], [1, 2, 3, 4, 5, 1]], 1) == [[0, 0], [1, 4], [1, 0], [2, 5], [2, 0]]


def test_c2_r1():
    # [R1/fronteira] Lista vazia de entrada retorna lista vazia (exemplo 2 da docstring)
    assert get_row([], 1) == []


def test_c3_r1():
    # [R1/normal] Linhas vazias são ignoradas e as coordenadas usam o índice real da linha (exemplo 3 da docstring)
    assert get_row([[], [1], [1, 2, 3]], 3) == [[2, 2]]


def test_c4_r1():
    # [R1/fronteira] Valor x não presente em nenhuma linha retorna lista vazia
    assert get_row([[1, 2], [3, 4]], 9) == []


def test_c5_r1():
    # [R1/fronteira] Matriz contendo apenas linhas vazias retorna lista vazia
    assert get_row([[], [], []], 1) == []


def test_c6_r1():
    # [R1/normal] Valor presente apenas na primeira coluna de uma linha: coordenada (linha, 0) é retornada
    assert get_row([[5, 1, 2], [3, 4, 5]], 5) == [[0, 0], [1, 2]]


def test_c7_r1():
    # [R1/normal] Ordenação por linha ascendente mesmo quando o valor ocorre em várias linhas fora de ordem de posição
    assert get_row([[0, 7], [7, 0], [0, 0, 7]], 7) == [[0, 1], [1, 0], [2, 2]]


def test_c8_r1():
    # [R1/normal] Dentro de uma mesma linha, colunas são ordenadas em ordem decrescente
    assert get_row([[2, 2, 2]], 2) == [[0, 2], [0, 1], [0, 0]]


def test_c9_r1():
    # [R1/fronteira] Lista com uma única linha contendo um único elemento que é o valor procurado
    assert get_row([[4]], 4) == [[0, 0]]


def test_c10_r1():
    # [R1/fronteira] Valor x igual a zero é tratado como qualquer outro inteiro
    assert get_row([[0, 1], [1, 0]], 0) == [[0, 0], [1, 1]]
