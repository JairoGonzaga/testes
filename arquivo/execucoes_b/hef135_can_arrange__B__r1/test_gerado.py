"""Testes gerados pela condição B (agente) para hef135_can_arrange."""

import math

import pytest

from alvo import can_arrange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: o primeiro elemento que não é maior que o anterior está no índice 3 (valor 3 < 4)
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: array estritamente crescente não possui elemento menor que o anterior, retorna -1
    assert can_arrange([1, 2, 3]) == -1


def test_c3_r1():
    # [R1/fronteira] Array com apenas dois elementos em ordem decrescente: a quebra ocorre no índice 1
    assert can_arrange([2, 1]) == 1


def test_c4_r1():
    # [R1/fronteira] Array com dois elementos em ordem crescente: não há quebra, retorna -1
    assert can_arrange([1, 2]) == -1


def test_c5_r1():
    # [R1/fronteira] Array com um único elemento não possui elemento precedente, retorna -1
    assert can_arrange([5]) == -1


def test_c6_r1():
    # [R1/fronteira] Array vazio não possui elementos, retorna -1
    assert can_arrange([]) == -1


def test_c7_r1():
    # [R1/normal] Quando há mais de uma quebra, deve retornar o MAIOR índice, não o primeiro
    assert can_arrange([5, 4, 3, 2, 1]) == 4


def test_c8_r1():
    # [R1/normal] Quebra no início do array (índice 1) seguida de crescimento e nova quebra no fim; deve retornar o último índice de quebra
    assert can_arrange([3, 1, 2, 0, 5]) == 3


def test_c9_r1():
    # [R1/normal] Quebra apenas no último índice do array
    assert can_arrange([1, 2, 3, 4, 0]) == 4


def test_c10_r1():
    # [R1/normal] Valores negativos: a comparação segue a ordem numérica; -1 após -2 é crescente, -3 após -1 é quebra no índice 2
    assert can_arrange([-3, -2, -1, -3]) == 3


def test_c11_r1():
    # [R1/normal] Array com valores de ponto flutuante, quebra no índice 2
    assert can_arrange([1.5, 2.5, 2.0, 3.0]) == 2
