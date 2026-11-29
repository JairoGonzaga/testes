"""Testes gerados pela condição B (agente) para hef135_can_arrange."""

import math

import pytest

from alvo import can_arrange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: o último índice em que o elemento não é maior que o anterior é 3 (4 > 3)
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: array estritamente crescente não possui elemento menor que o anterior, retorna -1
    assert can_arrange([1, 2, 3]) == -1


def test_c3_r1():
    # [R1/normal] Array em ordem decrescente: todo elemento a partir do índice 1 é menor que o anterior, o maior índice é o último
    assert can_arrange([5, 4, 3, 2, 1]) == 4


def test_c4_r1():
    # [R1/normal] Quando há mais de uma quebra, retorna o maior índice (último elemento que não é maior que o anterior)
    assert can_arrange([1, 3, 2, 5, 4, 6]) == 4


def test_c5_r1():
    # [R1/fronteira] Quebra apenas na segunda posição (índice 1), restante crescente
    assert can_arrange([2, 1, 3, 4]) == 1


def test_c6_r1():
    # [R1/fronteira] Quebra no último índice possível (índice 1 em um array de dois elementos decrescentes)
    assert can_arrange([2, 1]) == 1


def test_c7_r1():
    # [R1/fronteira] Array com um único elemento não possui elemento precedente; retorna -1
    assert can_arrange([7]) == -1


def test_c8_r1():
    # [R1/fronteira] Array vazio não possui nenhum elemento; retorna -1
    assert can_arrange([]) == -1


def test_c9_r1():
    # [R1/normal] Quebra no início com valores negativos: -1 não é maior que... (elemento -3 é menor que -1), índice 1
    assert can_arrange([-1, -3, 0]) == 1


def test_c10_r1():
    # [R1/normal] Quebra no último índice de um array maior, com o último elemento menor que o penúltimo
    assert can_arrange([1, 2, 3, 4, 0]) == 4
