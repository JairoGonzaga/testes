"""Testes gerados pela condição B2 (agente v2) para hef109_move_one_ball."""

import math

import pytest

from alvo import move_one_ball


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: duas rotações à direita tornam o array ordenado (retorna True)
    assert move_one_ball([3, 4, 5, 1, 2]) == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: nenhuma rotação à direita permite ordenação não decrescente (retorna False)
    assert move_one_ball([3, 5, 4, 1, 2]) == False


def test_c3_r1():
    # [R1/fronteira] Array vazio retorna True (regra explícita)
    assert move_one_ball([]) == True


def test_c4_r1():
    # [R1/fronteira] Array com um único elemento já está ordenado, retorna True
    assert move_one_ball([7]) == True


def test_c5_r1():
    # [R1/normal] Array já ordenado (zero rotações) retorna True
    assert move_one_ball([1, 2, 3, 4, 5]) == True


def test_c6_r1():
    # [R1/normal] Uma única rotação à direita de um array ordenado retorna True
    assert move_one_ball([5, 1, 2, 3, 4]) == True


def test_c7_r1():
    # [R1/normal] Rotação de N-1 posições (equivalente a uma rotação à esquerda) de array ordenado retorna True
    assert move_one_ball([2, 3, 4, 5, 1]) == True


def test_c8_r1():
    # [R1/normal] Array de dois elementos fora de ordem, obtível por rotação, retorna True
    assert move_one_ball([2, 1]) == True


def test_c9_r1():
    # [R1/normal] Array de dois elementos já ordenado retorna True
    assert move_one_ball([1, 2]) == True


def test_c10_r1():
    # [R1/normal] Array de três elementos em ordem rotacionada retorna True
    assert move_one_ball([2, 3, 1]) == True


def test_c11_r1():
    # [R1/normal] Array de três elementos que não é rotação de array ordenado retorna False
    assert move_one_ball([1, 3, 2]) == False


def test_c12_r1():
    # [R1/normal] Array em ordem decrescente (não rotação de ordenado para N>2) retorna False
    assert move_one_ball([5, 4, 3, 2, 1]) == False


def test_c13_r1():
    # [R1/normal] Duas partes ordenadas trocadas com elemento deslocado no meio retorna False
    assert move_one_ball([1, 2, 6, 3, 4, 5]) == False


def test_c14_r1():
    # [R1/normal] Rotação de array com números negativos retorna True
    assert move_one_ball([-1, 0, 1, -5, -4, -3]) == True


def test_c15_r1():
    # [R1/normal] Array ordenado com números negativos e positivos sem rotação retorna True
    assert move_one_ball([-10, -3, 0, 4, 9]) == True


def test_c16_r1():
    # [R1/normal] Array com troca de dois elementos vizinhos (não rotação) retorna False
    assert move_one_ball([1, 2, 4, 3, 5]) == False


def test_c17_r1():
    # [R1/normal] Rotação de array longo ordenado retorna True
    assert move_one_ball([11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == True


def test_c18_r1():
    # [R1/normal] Array longo não rotacionado de um array ordenado (um elemento fora de lugar) retorna False
    assert move_one_ball([1, 2, 3, 4, 5, 6, 7, 9, 8, 10]) == False


def test_c19_r1():
    # [R1/normal] Array com maior elemento no início e restante ordenado retorna False
    assert move_one_ball([9, 1, 2, 3, 4]) == False


def test_c20_r1():
    # [R1/normal] Array com menor elemento no fim e demais fora de ordem retorna False
    assert move_one_ball([2, 4, 1, 3]) == False


def test_c21_r1():
    # [R1/normal] Array com valores grandes rotacionado retorna True
    assert move_one_ball([1000, 2000, 3000, 10, 100]) == True


def test_c22_r1():
    # [R1/normal] Array de inteiros ordenado com valor muito grande rotacionado retorna True
    assert move_one_ball([10**30, 1, 2, 3]) == True
