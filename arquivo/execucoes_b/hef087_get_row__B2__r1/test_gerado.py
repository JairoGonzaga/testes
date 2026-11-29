"""Testes gerados pela condição B2 (agente v2) para hef087_get_row."""

import math

import pytest

from alvo import get_row


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: x=1 em matriz irregular, coordenadas ordenadas por linha asc e coluna desc
    assert get_row([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 1, 6], [1, 2, 3, 4, 5, 1]], 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_c2_r1():
    # [R1/normal] Lista vazia de linhas retorna lista vazia
    assert get_row([], 1) == []


def test_c3_r1():
    # [R1/normal] Linhas vazias são ignoradas; ocorrência única em linha com 3 colunas
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_c4_r1():
    # [R1/normal] Valor não presente em nenhuma linha retorna lista vazia
    assert get_row([[1, 2], [3, 4]], 99) == []


def test_c5_r1():
    # [R1/normal] Matriz com apenas linhas vazias retorna lista vazia
    assert get_row([[], [], []], 1) == []


def test_c6_r1():
    # [R1/normal] Uma única linha com uma ocorrência de x
    assert get_row([[5]], 5) == [(0, 0)]


def test_c7_r1():
    # [R1/normal] Uma única linha com várias ocorrências: colunas em ordem decrescente
    assert get_row([[2, 1, 2, 1, 2]], 2) == [(0, 4), (0, 2), (0, 0)]


def test_c8_r1():
    # [R1/normal] Ordenação por linha ascendente mesmo quando a ocorrência de linha menor aparece depois na lista de entrada
    assert get_row([[0, 0], [0, 7], [7, 0]], 7) == [(0, 1), (1, 0)]


def test_c9_r1():
    # [R1/normal] Ocorrências em todas as linhas, uma por linha, ordenadas por linha
    assert get_row([[9, 0], [0, 9], [1, 9]], 9) == [(0, 0), (1, 1), (2, 1)]


def test_c10_r1():
    # [R1/normal] Valor zero é tratado como qualquer outro inteiro
    assert get_row([[0, 1, 0], [2, 0]], 0) == [(0, 2), (0, 0), (1, 1)]


def test_c11_r1():
    # [R1/normal] Valor negativo encontrado em matriz irregular
    assert get_row([[-1, 2], [3, -1, -1]], -1) == [(0, 0), (1, 2), (1, 1)]


def test_c12_r1():
    # [R1/normal] Valores repetidos em linhas diferentes com colunas diferentes
    assert get_row([[4, 4, 4], [4], [1, 4]], 4) == [(0, 2), (0, 1), (0, 0), (1, 0), (2, 1)]


def test_c13_r1():
    # [R1/normal] Linha com elementos não correspondentes e uma ocorrência no fim
    assert get_row([[1, 2, 3], [4, 5, 6], [7, 8, 1]], 1) == [(0, 0), (2, 2)]


def test_c14_r1():
    # [R1/normal] Linhas de tamanhos muito distintos, ocorrências em linha longa e curta
    assert get_row([[1], [2, 3, 4, 5, 6, 7, 8, 9, 1]], 1) == [(0, 0), (1, 8)]


def test_c15_r1():
    # [R1/normal] Valor string-like não é igual a inteiro: nenhum match esperado para x inexistente em tipos diferentes
    assert get_row([[1, 2, 3]], 4) == []


def test_c16_r1():
    # [R1/fronteira] Ocorrência na primeira coluna da primeira linha (menor coordenada possível)
    assert get_row([[8, 1]], 8) == [(0, 0)]


def test_c17_r1():
    # [R1/fronteira] Ocorrência apenas na última posição da última linha
    assert get_row([[1, 2], [3, 4, 5]], 5) == [(1, 2)]


def test_c18_r1():
    # [R1/fronteira] Linha vazia entre linhas com ocorrências não altera coordenadas (índices de linha continuam contando)
    assert get_row([[3], [], [3]], 3) == [(0, 0), (2, 0)]


def test_c19_r1():
    # [R1/fronteira] Lista de linhas com um único elemento que não casa com x
    assert get_row([[0]], 1) == []


def test_c20_r1():
    # [R1/fronteira] Valor grande dentro de int, presente em única posição
    assert get_row([[1, 10**30]], 10**30) == [(0, 1)]


def test_c21_r1():
    # [R1/invalida] Argumento lst não é uma lista de listas: lançar exceção ao iterar um elemento não iterável ou tratar como entrada inválida
    with pytest.raises(TypeError):
        get_row(5, 1)
