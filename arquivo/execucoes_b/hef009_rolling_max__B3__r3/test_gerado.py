"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef009_rolling_max."""

import math

import pytest

from alvo import rolling_max


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: sequência com subidas e quedas, máximo acumulado
    r = rolling_max([1, 2, 3, 2, 3, 4, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 3, 3, 4, 4]


def test_c2_r1():
    # [R1/normal] Sequência estritamente crescente: cada elemento é o próprio máximo
    r = rolling_max([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4, 5]


def test_c3_r1():
    # [R1/normal] Sequência estritamente decrescente: o máximo permanece o primeiro elemento
    r = rolling_max([5, 4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [5, 5, 5, 5, 5]


def test_c4_r1():
    # [R1/normal] Todos os elementos iguais: máximo constante
    r = rolling_max([7, 7, 7, 7])
    assert type(r).__name__ == 'list'
    assert r == [7, 7, 7, 7]


def test_c5_r1():
    # [R1/normal] Máximo no meio da sequência, depois queda
    r = rolling_max([2, 9, 4, 1])
    assert type(r).__name__ == 'list'
    assert r == [2, 9, 9, 9]


def test_c6_r1():
    # [R1/normal] Valores negativos: máximo acumulado entre negativos
    r = rolling_max([-3, -1, -2, -5])
    assert type(r).__name__ == 'list'
    assert r == [-3, -1, -1, -1]


def test_c7_r1():
    # [R1/normal] Mistura de negativos e positivos com zero
    r = rolling_max([-4, 0, -1, 3, -2])
    assert type(r).__name__ == 'list'
    assert r == [-4, 0, 0, 3, 3]


def test_c8_r1():
    # [R1/normal] Maior valor no último elemento
    r = rolling_max([1, 2, 3, 10])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 10]


def test_c9_r1():
    # [R1/normal] Repetição do máximo após queda não altera o acumulado
    r = rolling_max([3, 1, 3, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 3, 3, 3]


def test_c10_r1():
    # [R1/normal] Zeros intercalados com valores positivos
    r = rolling_max([0, 0, 2, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 2, 2, 2]


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento: resultado é a própria lista
    r = rolling_max([42])
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c12_r1():
    # [R1/fronteira] Lista vazia: nenhum momento na sequência, resultado vazio
    r = rolling_max([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Dois elementos com o segundo maior
    r = rolling_max([1, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c14_r1():
    # [R1/fronteira] Dois elementos com o segundo menor
    r = rolling_max([2, 1])
    assert type(r).__name__ == 'list'
    assert r == [2, 2]


def test_c15_r1():
    # [R1/fronteira] Dois elementos iguais
    r = rolling_max([5, 5])
    assert type(r).__name__ == 'list'
    assert r == [5, 5]


def test_c16_r1():
    # [R1/fronteira] Valor zero isolado como único elemento
    r = rolling_max([0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c17_r1():
    # [R1/fronteira] Valor negativo isolado como único elemento
    r = rolling_max([-8])
    assert type(r).__name__ == 'list'
    assert r == [-8]


def test_c18_r1():
    # [R1/fronteira] Primeiro elemento é o máximo global, seguido de valores menores
    r = rolling_max([9, 1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [9, 9, 9, 9]


def test_c19_r1():
    # [R1/normal] Lista mais longa com padrão de subidas e quedas alternadas
    r = rolling_max([1, 3, 2, 5, 4, 6, 0, 7])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 3, 5, 5, 6, 6, 7]


def test_c20_r1():
    # [R1/normal] Valores grandes pequenos sem overflow, máximo acumulado
    r = rolling_max([100, 50, 200, 150])
    assert type(r).__name__ == 'list'
    assert r == [100, 100, 200, 200]
