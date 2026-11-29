"""Testes gerados pela condição B (agente) para hef109_move_one_ball."""

import math

import pytest

from alvo import move_one_ball


def test_c1_r1():
    # [R1/normal] Array rotacionado de forma que, com 2 right shifts, fica ordenado; deve retornar True (exemplo da docstring)
    assert move_one_ball([3, 4, 5, 1, 2]) == True


def test_c2_r1():
    # [R1/normal] Array que não pode ser ordenado por nenhum número de right shifts; deve retornar False (exemplo da docstring)
    assert move_one_ball([3, 5, 4, 1, 2]) == False


def test_c3_r1():
    # [R1/fronteira] Array vazio deve retornar True
    assert move_one_ball([]) == True


def test_c4_r1():
    # [R1/fronteira] Array com um único elemento já está ordenado (qualquer número de shifts resulta no mesmo array); deve retornar True
    assert move_one_ball([7]) == True


def test_c5_r1():
    # [R1/normal] Array já ordenado (zero right shifts necessários); deve retornar True
    assert move_one_ball([1, 2, 3, 4, 5]) == True


def test_c6_r1():
    # [R1/normal] Array ordenado em ordem inversa com mais de dois elementos não é rotação de ordenado; deve retornar False
    assert move_one_ball([5, 4, 3, 2, 1]) == False


def test_c7_r1():
    # [R1/normal] Rotação de one-shift de array ordenado (último elemento vai para o início); deve retornar True
    assert move_one_ball([5, 1, 2, 3, 4]) == True


def test_c8_r1():
    # [R1/normal] Array com dois elementos em ordem decrescente é rotação de ordenado (um right shift); deve retornar True
    assert move_one_ball([2, 1]) == True


def test_c9_r1():
    # [R1/normal] Array com dois elementos já ordenados; deve retornar True
    assert move_one_ball([1, 2]) == True
