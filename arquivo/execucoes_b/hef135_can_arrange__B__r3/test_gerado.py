"""Testes gerados pela condição B (agente) para hef135_can_arrange."""

import math

import pytest

from alvo import can_arrange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: o maior índice cujo elemento não é maior que o anterior é 3 (4 > 3 no índice 3)
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: array estritamente crescente não possui elemento que seja menor que o anterior, retorna -1
    assert can_arrange([1, 2, 3]) == -1


def test_c3_r1():
    # [R1/normal] Quando há mais de uma quebra de ordem, deve ser retornado o maior índice (queda em 2 no índice 4 e em 1 no índice 6)
    assert can_arrange([1, 3, 2, 5, 4, 6, 0]) == 6


def test_c4_r1():
    # [R1/normal] Quebra apenas no final do array retorna o índice do último elemento
    assert can_arrange([1, 2, 3, 0]) == 3


def test_c5_r1():
    # [R1/normal] Quebra apenas no início: o índice 1 é o único em que o elemento não é maior que o anterior
    assert can_arrange([3, 1, 2, 4]) == 1


def test_c6_r1():
    # [R1/fronteira] Array com dois elementos em ordem crescente retorna -1
    assert can_arrange([1, 2]) == -1


def test_c7_r1():
    # [R1/fronteira] Array com dois elementos em ordem decrescente: a quebra está no índice 1
    assert can_arrange([2, 1]) == 1


def test_c8_r1():
    # [R1/fronteira] Array com um único elemento não possui elemento anterior, retorna -1
    assert can_arrange([5]) == -1


def test_c9_r1():
    # [R1/fronteira] Array vazio não possui elementos que violem a regra, retorna -1
    assert can_arrange([]) == -1


def test_c10_r1():
    # [R1/fronteira] Valores negativos são tratados pela mesma comparação com o elemento anterior
    assert can_arrange([-3, -2, -5, -1]) == 2
