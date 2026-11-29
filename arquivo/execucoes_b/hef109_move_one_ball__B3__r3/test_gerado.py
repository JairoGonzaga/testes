"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef109_move_one_ball."""

import math

import pytest

from alvo import move_one_ball


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: rotacao de 2 posicoes resulta em ordenado
    r = move_one_ball([3, 4, 5, 1, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: nao existe rotacao que ordene a lista
    r = move_one_ball([3, 5, 4, 1, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] Lista ja ordenada (zero deslocamentos de direita)
    r = move_one_ball([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Rotacao de uma posicao a direita de lista ordenada
    r = move_one_ball([5, 1, 2, 3, 4])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Rotacao de N-1 posicoes (equivale a rotacao de uma posicao a esquerda)
    r = move_one_ball([2, 3, 4, 5, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Lista desordenada que nao e rotacao de ordenada (troca simples)
    r = move_one_ball([1, 3, 2, 4, 5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Lista reversa com N>2 nao pode ser ordenada por rotacao
    r = move_one_ball([3, 2, 1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] Rotacao de lista de inteiros negativos
    r = move_one_ball([-1, 0, 1, -3, -2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] Rotacao de lista com valores grandes e pequenos misturados
    r = move_one_ball([10, 20, 30, 1, 5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/fronteira] Lista vazia deve retornar True
    r = move_one_ball([])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] Lista com um unico elemento e sempre ordenada
    r = move_one_ball([7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/fronteira] Lista com dois elementos em ordem crescente
    r = move_one_ball([1, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] Lista com dois elementos em ordem decrescente (rotacao de 1 posicao resolve)
    r = move_one_ball([2, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/fronteira] Lista de tres elementos rotacionada em 1 posicao (limite inferior de deslocamento)
    r = move_one_ball([3, 1, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Lista de tres elementos nao rotacionavel (permutacao 1-3-2)
    r = move_one_ball([1, 3, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] Menor valor no meio da lista: nao ha rotacao que ordene
    r = move_one_ball([2, 3, 1, 4, 5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] Lista com dois blocos crescentes invertidos mas com elemento fora de lugar
    r = move_one_ball([4, 5, 6, 2, 3, 1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/fronteira] Lista com zero e numeros negativos rotacionada
    r = move_one_ball([0, -2, -1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/invalida] Entrada do tipo string em vez de lista
    r = move_one_ball('abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c23_r1():
    # [R1/normal] Lista de floats ordenavel por rotacao
    r = move_one_ball([2.5, 3.5, 0.5, 1.5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c24_r1():
    # [R1/normal] Lista com strings nao rotacionavel para ordem crescente
    r = move_one_ball(['b', 'c', 'a'])
    assert type(r).__name__ == 'bool'
    assert r == True
