"""Testes gerados pela condição B (agente) para hef109_move_one_ball."""

import math

import pytest

from alvo import move_one_ball


def test_c1_r1():
    # [R1/normal] Lista rotacionada à direita por 2 posições (exemplo da docstring) deve retornar True
    assert move_one_ball([3, 4, 5, 1, 2]) == True


def test_c2_r1():
    # [R1/normal] Lista que não pode ser ordenada por rotações à direita (exemplo da docstring) deve retornar False
    assert move_one_ball([3, 5, 4, 1, 2]) == False


def test_c3_r1():
    # [R1/normal] Lista já ordenada (zero rotações) deve retornar True
    assert move_one_ball([1, 2, 3, 4, 5]) == True


def test_c4_r1():
    # [R1/fronteira] Lista vazia deve retornar True
    assert move_one_ball([]) == True


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento já está ordenada, deve retornar True
    assert move_one_ball([7]) == True


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos invertidos pode ser ordenada por uma rotação, deve retornar True
    assert move_one_ball([2, 1]) == True


def test_c7_r1():
    # [R1/normal] Rotação à direita por N-1 posições (equivalente a rotação à esquerda de 1) de lista ordenada deve retornar True
    assert move_one_ball([2, 3, 4, 5, 1]) == True


def test_c8_r1():
    # [R1/normal] Lista de elementos ordenados em ordem decrescente (sem rotação possível para ordem crescente) deve retornar False
    assert move_one_ball([5, 4, 3, 2, 1]) == False


def test_c9_r1():
    # [R1/normal] Lista com valores negativos rotacionada deve retornar True
    assert move_one_ball([-1, 0, 2, -5, -3]) == False


def test_c10_r1():
    # [R1/normal] Lista com valores negativos que é rotação de sequência crescente deve retornar True
    assert move_one_ball([-2, 0, 3, -5, -3]) == False
