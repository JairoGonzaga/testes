"""Testes gerados pela condição B2 (agente v2) para hef009_rolling_max."""

import math

import pytest

from alvo import rolling_max


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: máximo acumulado em sequência mista
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_c2_r1():
    # [R1/normal] Lista com um único elemento retorna o próprio elemento
    assert rolling_max([5]) == [5]


def test_c3_r1():
    # [R1/normal] Sequência estritamente crescente: cada posição é o próprio elemento
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_c4_r1():
    # [R1/normal] Sequência estritamente decrescente: o máximo acumulado permanece o primeiro elemento
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_c5_r1():
    # [R1/normal] Todos os elementos iguais: resultado constante
    assert rolling_max([7, 7, 7, 7]) == [7, 7, 7, 7]


def test_c6_r1():
    # [R1/normal] Máximo ocorre no meio e depois é mantido
    assert rolling_max([1, 9, 2, 3]) == [1, 9, 9, 9]


def test_c7_r1():
    # [R1/normal] Valores negativos: o máximo acumulado respeita a ordem numérica
    assert rolling_max([-5, -3, -4, -1, -2]) == [-5, -3, -3, -1, -1]


def test_c8_r1():
    # [R1/normal] Mistura de negativos e positivos com zero
    assert rolling_max([-2, 0, -1, 3, -4]) == [-2, 0, 0, 3, 3]


def test_c9_r1():
    # [R1/normal] Novo máximo aparece apenas no último elemento
    assert rolling_max([1, 1, 1, 10]) == [1, 1, 1, 10]


def test_c10_r1():
    # [R1/normal] Máximo global no início, seguido de valores menores
    assert rolling_max([10, 1, 2, 3]) == [10, 10, 10, 10]


def test_c11_r1():
    # [R1/normal] Duas ocorrências do mesmo valor máximo com elementos menores entre elas
    assert rolling_max([3, 1, 3, 2, 3]) == [3, 3, 3, 3, 3]


def test_c12_r1():
    # [R1/normal] Sequência alternada subindo e descendo com picos crescentes
    assert rolling_max([2, 1, 4, 3, 6, 5]) == [2, 2, 4, 4, 6, 6]


def test_c13_r1():
    # [R1/normal] Valores grandes preservados corretamente
    assert rolling_max([1000000, 999999, 1000001]) == [1000000, 1000000, 1000001]


def test_c14_r1():
    # [R1/fronteira] Lista vazia: nenhum momento na sequência, resultado vazio
    assert rolling_max([]) == []


def test_c15_r1():
    # [R1/fronteira] Lista de dois elementos com segundo maior
    assert rolling_max([1, 2]) == [1, 2]


def test_c16_r1():
    # [R1/fronteira] Lista de dois elementos com segundo menor
    assert rolling_max([2, 1]) == [2, 2]


def test_c17_r1():
    # [R1/fronteira] Lista de dois elementos iguais
    assert rolling_max([4, 4]) == [4, 4]


def test_c18_r1():
    # [R1/fronteira] Máximo acumulado com zero como único valor
    assert rolling_max([0]) == [0]


def test_c19_r1():
    # [R1/fronteira] Inteiro muito grande (além de 64 bits) é tratado como inteiro comum
    assert rolling_max([10**30, 10**30 - 1, 10**30 + 1]) == [10**30, 10**30, 10**30 + 1]


def test_c20_r1():
    # [R1/fronteira] Valor mínimo negativo em início de sequência seguido de valores maiores
    assert rolling_max([-1000000, -999999, 0]) == [-1000000, -999999, 0]
