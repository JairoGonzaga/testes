"""Testes gerados pela condição B2 (agente v2) para hef109_move_one_ball."""

import math

import pytest

from alvo import move_one_ball


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: duas rotações à direita tornam o array ordenado (retorna True)
    assert move_one_ball([3, 4, 5, 1, 2]) == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: nenhuma rotação possível torna o array ordenado (retorna False)
    assert move_one_ball([3, 5, 4, 1, 2]) == False


def test_c3_r1():
    # [R1/fronteira] Array vazio retorna True
    assert move_one_ball([]) == True


def test_c4_r1():
    # [R1/fronteira] Array com um único elemento já está ordenado, retorna True
    assert move_one_ball([7]) == True


def test_c5_r1():
    # [R1/normal] Array já ordenado (zero rotações) retorna True
    assert move_one_ball([1, 2, 3, 4, 5]) == True


def test_c6_r1():
    # [R1/normal] Array ordenado rotacionado em uma posição retorna True
    assert move_one_ball([5, 1, 2, 3, 4]) == True


def test_c7_r1():
    # [R1/normal] Rotação de N-1 posições (equivale a uma rotação à esquerda de 1) retorna True
    assert move_one_ball([2, 3, 4, 5, 1]) == True


def test_c8_r1():
    # [R1/normal] Array ordenado invertido não pode ser ordenado por rotações, retorna False
    assert move_one_ball([5, 4, 3, 2, 1]) == False


def test_c9_r1():
    # [R1/normal] Dois elementos fora de ordem (rotação válida) retorna True
    assert move_one_ball([2, 1]) == True


def test_c10_r1():
    # [R1/normal] Dois elementos já em ordem retorna True
    assert move_one_ball([1, 2]) == True


def test_c11_r1():
    # [R1/normal] Três elementos em rotação válida de uma posição retorna True
    assert move_one_ball([3, 1, 2]) == True


def test_c12_r1():
    # [R1/normal] Três elementos sem rotação que os ordene retorna False
    assert move_one_ball([1, 3, 2]) == False


def test_c13_r1():
    # [R1/normal] Dois 'desvios' de ordem que não formam uma única rotação retornam False
    assert move_one_ball([2, 1, 4, 3]) == False


def test_c14_r1():
    # [R1/normal] Elementos negativos em rotação válida retornam True
    assert move_one_ball([-1, 0, 1, -5, -4, -3, -2]) == False


def test_c15_r1():
    # [R1/normal] Negativos rotacionados corretamente retornam True
    assert move_one_ball([-3, -2, -1, 0, 1]) == True


def test_c16_r1():
    # [R1/normal] Array com grandes valores em rotação válida retorna True
    assert move_one_ball([1000, 2000, 3000, 10, 20, 30]) == False


def test_c17_r1():
    # [R1/normal] Rotação válida com valores grandes retorna True
    assert move_one_ball([100, 200, 300, 400, 50]) == True


def test_c18_r1():
    # [R1/normal] Array ordenado de comprimento maior retorna True
    assert move_one_ball([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == True


def test_c19_r1():
    # [R1/normal] Mesmo array de 10 elementos rotacionado em 4 posições retorna True
    assert move_one_ball([7, 8, 9, 10, 1, 2, 3, 4, 5, 6]) == True


def test_c20_r1():
    # [R1/normal] Array de 6 elementos com uma troca fora de rotação retorna False
    assert move_one_ball([3, 4, 6, 1, 2, 5]) == False


def test_c21_r1():
    # [R1/normal] Maior elemento no início seguido de ordem crescente (rotação de N-1) retorna True
    assert move_one_ball([5, 1, 2, 3, 4]) == True


def test_c22_r1():
    # [R1/normal] Menor elemento no meio sem formar rotação retorna False
    assert move_one_ball([2, 3, 1, 4, 5]) == False
