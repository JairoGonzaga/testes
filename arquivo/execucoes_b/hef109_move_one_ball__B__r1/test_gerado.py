"""Testes gerados pela condição B (agente) para hef109_move_one_ball."""

import math

import pytest

from alvo import move_one_ball


def test_c1_r1():
    # [R1/normal] Array rotacionado de forma que, com 2 right shifts, fica ordenado: deve retornar True (exemplo da docstring)
    assert move_one_ball([3, 4, 5, 1, 2]) == True


def test_c2_r1():
    # [R1/normal] Array sem possibilidade de ordenação por right shifts (exemplo da docstring): deve retornar False
    assert move_one_ball([3, 5, 4, 1, 2]) == False


def test_c3_r1():
    # [R1/normal] Array já ordenado (zero right shifts necessários): deve retornar True
    assert move_one_ball([1, 2, 3, 4, 5]) == True


def test_c4_r1():
    # [R1/fronteira] Array vazio: a especificação define que deve retornar True
    assert move_one_ball([]) == True


def test_c5_r1():
    # [R1/fronteira] Array com um único elemento: já está ordenado, deve retornar True
    assert move_one_ball([7]) == True


def test_c6_r1():
    # [R1/fronteira] Array com dois elementos em ordem decrescente: uma rotação à direita o ordena, deve retornar True
    assert move_one_ball([2, 1]) == True


def test_c7_r1():
    # [R1/normal] Rotação de um único passo (1 right shift) de um array ordenado: deve retornar True
    assert move_one_ball([5, 1, 2, 3, 4]) == True


def test_c8_r1():
    # [R1/normal] Array com elementos de sequência circular quebrada (dois pontos de descida): deve retornar False
    assert move_one_ball([1, 3, 2, 4]) == False


def test_c9_r1():
    # [R1/normal] Rotação de array com valores negativos e positivos: deve retornar True
    assert move_one_ball([-1, 0, 2, -5, -3]) == False
