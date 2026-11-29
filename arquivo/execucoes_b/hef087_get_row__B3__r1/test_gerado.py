"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef087_get_row."""

import math

import pytest

from alvo import get_row


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: x=1 em matriz irregular com múltiplas ocorrências por linha, ordenação por linha ascendente e coluna descendente
    r = get_row([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 1, 6], [1, 2, 3, 4, 5, 1]], 1)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_c2_r1():
    # [R1/fronteira] Lista externa vazia retorna lista vazia
    r = get_row([], 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com linhas vazias e linha de tamanho variável, x presente apenas na última linha na coluna 2
    r = get_row([[], [1], [1, 2, 3]], 3)
    assert type(r).__name__ == 'list'
    assert r == [(2, 2)]


def test_c4_r1():
    # [R1/fronteira] Todas as linhas são vazias, nenhum x encontrado
    r = get_row([[], [], []], 5)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/fronteira] x não existe em nenhuma posição da matriz
    r = get_row([[1, 2], [3, 4]], 9)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/fronteira] Matriz com um único elemento igual a x
    r = get_row([[7]], 7)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0)]


def test_c7_r1():
    # [R1/fronteira] Matriz com um único elemento diferente de x
    r = get_row([[7]], 8)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c8_r1():
    # [R1/normal] x aparece uma única vez no meio da matriz
    r = get_row([[0, 0, 0], [0, 5, 0], [0, 0, 0]], 5)
    assert type(r).__name__ == 'list'
    assert r == [(1, 1)]


def test_c9_r1():
    # [R1/normal] Ordenação por linha ascendente: ocorrências em três linhas, retornadas na ordem de linha crescente
    r = get_row([[2, 2], [2, 2], [2, 2]], 2)
    assert type(r).__name__ == 'list'
    assert r == [(0, 1), (0, 0), (1, 1), (1, 0), (2, 1), (2, 0)]


def test_c10_r1():
    # [R1/normal] Ordenação de colunas descendente dentro da mesma linha com x em todas as colunas
    r = get_row([[4, 4, 4, 4]], 4)
    assert type(r).__name__ == 'list'
    assert r == [(0, 3), (0, 2), (0, 1), (0, 0)]


def test_c11_r1():
    # [R1/fronteira] x na primeira coluna e última coluna da mesma linha (ordem descendente: última antes da primeira)
    r = get_row([[3, 0, 3]], 3)
    assert type(r).__name__ == 'list'
    assert r == [(0, 2), (0, 0)]


def test_c12_r1():
    # [R1/fronteira] x na primeira linha e na última linha, linhas intermediárias sem x
    r = get_row([[9], [0], [9]], 9)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (2, 0)]


def test_c13_r1():
    # [R1/normal] Linhas de tamanhos diferentes contendo x em colunas distintas
    r = get_row([[1], [0, 1], [0, 0, 1, 1]], 1)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 1), (2, 3), (2, 2)]


def test_c14_r1():
    # [R1/normal] Valor zero como x, com zeros espalhados
    r = get_row([[0, 1], [1, 0]], 0)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 1)]


def test_c15_r1():
    # [R1/normal] Valor negativo como x
    r = get_row([[-1, 2], [3, -1]], -1)
    assert type(r).__name__ == 'list'
    assert r == [(0, 0), (1, 1)]


def test_c16_r1():
    # [R1/fronteira] x com valor igual ao maior inteiro presente na matriz
    r = get_row([[1, 5], [5, 2]], 5)
    assert type(r).__name__ == 'list'
    assert r == [(0, 1), (1, 0)]


def test_c17_r1():
    # [R1/fronteira] x é um inteiro maior que todos os elementos da matriz
    r = get_row([[1, 2], [3, 4]], 100)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/normal] Uma única linha com x repetido em posições não consecutivas
    r = get_row([[1, 2, 1, 2, 1]], 1)
    assert type(r).__name__ == 'list'
    assert r == [(0, 4), (0, 2), (0, 0)]


def test_c19_r1():
    # [R1/normal] Matriz com linha vazia no início e x presente em linha posterior
    r = get_row([[], [6, 6]], 6)
    assert type(r).__name__ == 'list'
    assert r == [(1, 1), (1, 0)]


def test_c20_r1():
    # [R1/normal] Ordenação combinada: várias linhas, algumas com múltiplas ocorrências de x
    r = get_row([[1, 3, 1], [1], [2, 1]], 1)
    assert type(r).__name__ == 'list'
    assert r == [(0, 2), (0, 0), (1, 0), (2, 1)]
