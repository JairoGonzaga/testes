"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef009_rolling_max."""

import math

import pytest

from alvo import rolling_max


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: máximo acumulado com quedas e subidas intercaladas
    r = rolling_max([1, 2, 3, 2, 3, 4, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 3, 3, 4, 4]


def test_c2_r1():
    # [R1/normal] Sequência estritamente crescente: cada elemento é o novo máximo
    r = rolling_max([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4, 5]


def test_c3_r1():
    # [R1/normal] Sequência estritamente decrescente: o máximo permanece no primeiro elemento
    r = rolling_max([5, 4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [5, 5, 5, 5, 5]


def test_c4_r1():
    # [R1/normal] Todos os elementos iguais: máximo constante
    r = rolling_max([7, 7, 7, 7])
    assert type(r).__name__ == 'list'
    assert r == [7, 7, 7, 7]


def test_c5_r1():
    # [R1/normal] Máximo no meio da lista, depois valores menores
    r = rolling_max([2, 9, 4, 1])
    assert type(r).__name__ == 'list'
    assert r == [2, 9, 9, 9]


def test_c6_r1():
    # [R1/normal] Valores negativos com maior absoluto menor que o positivo seguinte
    r = rolling_max([-3, -1, -5, 0, -2])
    assert type(r).__name__ == 'list'
    assert r == [-3, -1, -1, 0, 0]


def test_c7_r1():
    # [R1/normal] Mistura de negativos e positivos com máximo mudando de sinal
    r = rolling_max([-10, -4, 3, -1, 8, 2])
    assert type(r).__name__ == 'list'
    assert r == [-10, -4, 3, 3, 8, 8]


def test_c8_r1():
    # [R1/normal] Zeros intercalados com valores positivos
    r = rolling_max([0, 0, 1, 0, 2, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 1, 1, 2, 2]


def test_c9_r1():
    # [R1/normal] Repetição do máximo ao longo da lista
    r = rolling_max([4, 4, 2, 4, 1, 4])
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 4, 4, 4, 4]


def test_c10_r1():
    # [R1/normal] Maior valor no final da lista
    r = rolling_max([1, 3, 2, 5])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 3, 5]


def test_c11_r1():
    # [R1/normal] Valores grandes próximos entre si
    r = rolling_max([1000, 999, 1001, 500])
    assert type(r).__name__ == 'list'
    assert r == [1000, 1000, 1001, 1001]


def test_c12_r1():
    # [R1/fronteira] Lista com um único elemento: resultado é a própria lista
    r = rolling_max([42])
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c13_r1():
    # [R1/fronteira] Lista com dois elementos em ordem crescente
    r = rolling_max([1, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c14_r1():
    # [R1/fronteira] Lista com dois elementos em ordem decrescente
    r = rolling_max([2, 1])
    assert type(r).__name__ == 'list'
    assert r == [2, 2]


def test_c15_r1():
    # [R1/fronteira] Lista vazia: resultado esperado é lista vazia
    r = rolling_max([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c16_r1():
    # [R1/fronteira] Limite de valor zero como primeiro elemento seguido de negativo
    r = rolling_max([0, -1])
    assert type(r).__name__ == 'list'
    assert r == [0, 0]


def test_c17_r1():
    # [R1/fronteira] Par de elementos iguais: máximo não se altera
    r = rolling_max([3, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 3]


def test_c18_r1():
    # [R1/invalida] Entrada que não é lista de inteiros (string) — comportamento não definido nas regras; caso de rejeição
    r = rolling_max('abc')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c']
