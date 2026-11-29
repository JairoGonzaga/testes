"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef109_move_one_ball."""

import math

import pytest

from alvo import move_one_ball


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: rotação de 2 posições torna a lista ordenada
    r = move_one_ball([3, 4, 5, 1, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: nenhuma rotação produz ordem não decrescente
    r = move_one_ball([3, 5, 4, 1, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/fronteira] Lista vazia deve retornar True
    r = move_one_ball([])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento já está ordenada
    r = move_one_ball([7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Lista já ordenada (zero rotações) deve retornar True
    r = move_one_ball([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Lista em ordem decrescente não é rotação de ordenada (N>2)
    r = move_one_ball([5, 4, 3, 2, 1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Rotação de uma posição: último elemento move-se para o início
    r = move_one_ball([5, 1, 2, 3, 4])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] Rotação de N-1 posições (equivale a uma rotação à esquerda de 1)
    r = move_one_ball([2, 3, 4, 5, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/fronteira] Duas posições fora de ordem em lista de dois elementos: rotação resolve
    r = move_one_ball([2, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/fronteira] Lista de dois elementos já ordenada
    r = move_one_ball([1, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Lista de três elementos, rotação de uma posição resolve
    r = move_one_ball([3, 1, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/normal] Lista de três elementos, nenhuma rotação ordena (1 e 3 trocados)
    r = move_one_ball([1, 3, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Elementos negativos com rotação que resolve
    r = move_one_ball([-1, 0, 2, -5, -3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] Elementos negativos sem rotação possível
    r = move_one_ball([-2, -1, -4, 0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] Lista com zero e inteiros positivos rotacionada
    r = move_one_ball([0, 10, 20, 1, 5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] Duas partes ordenadas fora de ordem (padrão não rotacionável)
    r = move_one_ball([1, 3, 2, 4, 5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] Rotação de metade do array
    r = move_one_ball([4, 5, 6, 1, 2, 3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] Maior elemento no meio, sequência não rotacionável
    r = move_one_ball([1, 5, 2, 3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] Tupla de entrada é aceita como sequência de inteiros e rotação resolve
    r = move_one_ball((3, 1, 2))
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Lista longa com rotação de 3 posições
    r = move_one_ball([6, 7, 8, 9, 1, 2, 3, 4, 5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] Lista longa não rotacionável por troca no final
    r = move_one_ball([1, 2, 3, 4, 6, 5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/fronteira] Lista com inteiros grandes e rotação de uma posição
    r = move_one_ball([1000000, 1000001, 999999])
    assert type(r).__name__ == 'bool'
    assert r == True
