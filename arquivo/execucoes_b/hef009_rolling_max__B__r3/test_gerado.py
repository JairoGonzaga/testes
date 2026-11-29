"""Testes gerados pela condição B (agente) para hef009_rolling_max."""

import math

import pytest

from alvo import rolling_max


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: máximo acumulado em uma sequência com subidas e quedas
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_c2_r1():
    # [R1/fronteira] Lista vazia deve resultar em lista vazia
    assert rolling_max([]) == []


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento: o máximo acumulado é o próprio elemento
    assert rolling_max([5]) == [5]


def test_c4_r1():
    # [R1/normal] Sequência estritamente crescente: cada posição repete o próprio valor
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_c5_r1():
    # [R1/normal] Sequência estritamente decrescente: o máximo acumulado permanece o primeiro elemento
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_c6_r1():
    # [R1/normal] Elementos iguais: o máximo permanece constante
    assert rolling_max([7, 7, 7, 7]) == [7, 7, 7, 7]


def test_c7_r1():
    # [R1/normal] Valores negativos: o máximo acumulado considera corretamente números negativos
    assert rolling_max([-3, -1, -2, -5, 0]) == [-3, -1, -1, -1, 0]


def test_c8_r1():
    # [R1/normal] Mistura de positivos e negativos com máximo no início e no meio
    assert rolling_max([2, -4, 6, -1, 3]) == [2, 2, 6, 6, 6]


def test_c9_r1():
    # [R1/fronteira] Zeros na sequência
    assert rolling_max([0, 0, 0]) == [0, 0, 0]


def test_c10_r1():
    # [R1/normal] Tamanho do resultado é igual ao tamanho da entrada (verificado pelo retorno completo com entrada de tamanho 6)
    assert rolling_max([1, 3, 2, 5, 4, 0]) == [1, 3, 3, 5, 5, 5]
