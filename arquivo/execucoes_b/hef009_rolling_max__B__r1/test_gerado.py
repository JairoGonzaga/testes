"""Testes gerados pela condição B (agente) para hef009_rolling_max."""

import math

import pytest

from alvo import rolling_max


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: máximo acumulado em uma sequência com subidas, quedas e repetições
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_c2_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia (nenhum máximo acumulado a produzir)
    assert rolling_max([]) == []


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento retorna o próprio elemento
    assert rolling_max([5]) == [5]


def test_c4_r1():
    # [R1/normal] Sequência estritamente crescente: cada posição é o próprio elemento
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_c5_r1():
    # [R1/normal] Sequência estritamente decrescente: o máximo acumulado permanece o primeiro elemento
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_c6_r1():
    # [R1/normal] Elementos repetidos iguais ao máximo atual mantêm o valor
    assert rolling_max([2, 2, 2, 2]) == [2, 2, 2, 2]


def test_c7_r1():
    # [R1/normal] Valores negativos são tratados corretamente como máximos acumulados
    assert rolling_max([-3, -1, -4, -2]) == [-3, -1, -1, -1]


def test_c8_r1():
    # [R1/normal] Mistura de negativos e positivos, incluindo zero
    assert rolling_max([0, -5, 3, -1, 7, 2]) == [0, 0, 3, 3, 7, 7]


def test_c9_r1():
    # [R1/fronteira] Máximo acumulado é atualizado exatamente no último elemento
    assert rolling_max([1, 1, 1, 9]) == [1, 1, 1, 9]


def test_c10_r1():
    # [R1/normal] Valores grandes inteiros são preservados sem perda
    assert rolling_max([10, 10**30, 5]) == [10, 10**30, 10**30]
