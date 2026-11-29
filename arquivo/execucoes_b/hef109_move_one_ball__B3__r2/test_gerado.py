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
    # [R1/normal] Exemplo da docstring: não existe rotação que ordene a lista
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
    # [R1/normal] Rotação de uma única posição (último elemento vai para o início)
    r = move_one_ball([2, 3, 4, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] Rotação de N-1 posições equivale a uma posição para a esquerda; lista ordenada apenas por uma rotação para a direita de tamanho N-1
    r = move_one_ball([2, 3, 4, 5, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] Lista de dois elementos em ordem invertida: uma rotação resolve
    r = move_one_ball([2, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/fronteira] Lista de dois elementos já ordenada
    r = move_one_ball([1, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Lista em ordem decrescente de 3 elementos não é rotação de ordenada
    r = move_one_ball([3, 2, 1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] Duas partes ordenadas trocadas de forma não circular (rotação impossível)
    r = move_one_ball([1, 3, 2, 4])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Lista com números negativos rotacionada
    r = move_one_ball([-1, 0, 2, -5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/normal] Lista ordenada com negativos deslocada: rotação de 3 posições
    r = move_one_ball([-3, -2, -1, 0, 1, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] Lista de tamanho 3 rotacionada uma vez
    r = move_one_ball([3, 1, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] Lista de tamanho 3 que não é rotação de ordenada
    r = move_one_ball([1, 3, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] Lista com elemento máximo no início e restante ordenado (rotação de N-1)
    r = move_one_ball([5, 1, 2, 3, 4])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] Lista com elemento mínimo no fim, demais fora de ordem circular
    r = move_one_ball([1, 2, 4, 3, 0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] Tupla como entrada deve ser aceita como sequência
    r = move_one_ball((4, 5, 1, 2, 3))
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Lista de floats rotacionada uma posição
    r = move_one_ball([1.5, 2.5, 0.5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] Lista de strings únicas em ordem rotacionada
    r = move_one_ball(['b', 'c', 'a'])
    assert type(r).__name__ == 'bool'
    assert r == True
