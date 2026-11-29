"""Testes gerados pela condição B (agente) para hef009_rolling_max."""

import math

import pytest

from alvo import rolling_max


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: máximo acumulado em uma sequência com subidas e quedas
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_c2_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia (nenhum elemento até o momento)
    assert rolling_max([]) == []


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento retorna a própria lista
    assert rolling_max([5]) == [5]


def test_c4_r1():
    # [R1/normal] Sequência estritamente crescente: o máximo acumulado é o próprio elemento
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_c5_r1():
    # [R1/normal] Sequência estritamente decrescente: o máximo acumulado permanece o primeiro elemento
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_c6_r1():
    # [R1/fronteira] Elementos repetidos iguais ao máximo atual mantêm o mesmo valor
    assert rolling_max([3, 3, 3, 3]) == [3, 3, 3, 3]


def test_c7_r1():
    # [R1/normal] Valores negativos: o máximo acumulado considera corretamente números negativos
    assert rolling_max([-5, -3, -4, -1, -2]) == [-5, -3, -3, -1, -1]


def test_c8_r1():
    # [R1/normal] Mistura de negativos e zero com o máximo inicial sendo negativo
    assert rolling_max([-1, 0, -2, 3, -4]) == [-1, 0, 0, 3, 3]


def test_c9_r1():
    # [R1/fronteira] Inteiros muito grandes são tratados sem perda de precisão
    assert rolling_max([10**30, 10**29, 10**31]) == [10**30, 10**30, 10**31]
