"""Testes gerados pela condição B2 (agente v2) para hef109_move_one_ball."""

import math

import pytest

from alvo import move_one_ball


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: rotação de 2 posições torna o array ordenado
    assert move_one_ball([3, 4, 5, 1, 2]) == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: nenhuma rotação produz ordem não-decrescente
    assert move_one_ball([3, 5, 4, 1, 2]) == False


def test_c3_r1():
    # [R1/fronteira] Lista vazia deve retornar True
    assert move_one_ball([]) == True


def test_c4_r1():
    # [R1/fronteira] Um único elemento já está ordenado
    assert move_one_ball([7]) == True


def test_c5_r1():
    # [R1/normal] Array já ordenado (zero rotações) retorna True
    assert move_one_ball([1, 2, 3, 4, 5]) == True


def test_c6_r1():
    # [R1/normal] Rotação de 1 posição à direita de array ordenado (último elemento vai para o início)
    assert move_one_ball([5, 1, 2, 3, 4]) == True


def test_c7_r1():
    # [R1/normal] Rotação com N-1 deslocamentos (equivalente a uma rotação à esquerda de 1)
    assert move_one_ball([2, 3, 4, 5, 1]) == True


def test_c8_r1():
    # [R1/normal] Array ordenado em ordem decrescente não pode ser ordenado por rotações (N>2)
    assert move_one_ball([5, 4, 3, 2, 1]) == False


def test_c9_r1():
    # [R1/normal] Dois elementos invertidos: rotação de 1 os ordena
    assert move_one_ball([2, 1]) == True


def test_c10_r1():
    # [R1/normal] Dois elementos já ordenados retornam True
    assert move_one_ball([1, 2]) == True


def test_c11_r1():
    # [R1/normal] Três elementos em rotação válida
    assert move_one_ball([2, 3, 1]) == True


def test_c12_r1():
    # [R1/normal] Três elementos sem rotação que os ordene (permutação 1,3,2)
    assert move_one_ball([1, 3, 2]) == False


def test_c13_r1():
    # [R1/normal] Três elementos em ordem decrescente não são rotação de ordenado
    assert move_one_ball([3, 2, 1]) == False


def test_c14_r1():
    # [R1/normal] Array com números negativos em rotação válida
    assert move_one_ball([0, 2, -5, -3]) == False


def test_c15_r1():
    # [R1/normal] Array com números negativos rotacionado de forma válida
    assert move_one_ball([-1, 0, 2, -5]) == False


def test_c16_r1():
    # [R1/normal] Negativos ordenados rotacionados por 2 posições
    assert move_one_ball([-2, 0, 3, -5, -4]) == False


def test_c17_r1():
    # [R1/normal] Negativos em ordem crescente rotacionada à direita
    assert move_one_ball([-3, -1, -4]) == True


def test_c18_r1():
    # [R1/normal] Array longo rotacionado por metade dos elementos
    assert move_one_ball([6, 7, 8, 9, 10, 1, 2, 3, 4, 5]) == True


def test_c19_r1():
    # [R1/normal] Array longo com uma troca de vizinhos fora de ordem
    assert move_one_ball([1, 2, 3, 5, 4, 6, 7]) == False


def test_c20_r1():
    # [R1/normal] Array longo ordenado com rotação de N-2 posições
    assert move_one_ball([3, 4, 5, 6, 7, 8, 1, 2]) == True


def test_c21_r1():
    # [R1/normal] Elementos grandes em rotação válida
    assert move_one_ball([1000000, 2000000, 5, 10]) == True


def test_c22_r1():
    # [R1/normal] Duas ordens cíclicas distintas: permutação que não é rotação de ordenado
    assert move_one_ball([1, 4, 2, 3]) == False
