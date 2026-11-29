"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef009_rolling_max."""

import math

import pytest

from alvo import rolling_max


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: máximos acumulados com valores repetidos e quedas
    r = rolling_max([1, 2, 3, 2, 3, 4, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 3, 3, 4, 4]


def test_c2_r1():
    # [R1/normal] Sequência estritamente crescente: cada elemento é o próprio máximo acumulado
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
    # [R1/normal] Valores negativos com pico positivo no meio
    r = rolling_max([-3, -1, -5, 2, -4])
    assert type(r).__name__ == 'list'
    assert r == [-3, -1, -1, 2, 2]


def test_c6_r1():
    # [R1/normal] Todos negativos: máximo acumulado vai subindo até o maior negativo
    r = rolling_max([-10, -8, -9, -2, -6])
    assert type(r).__name__ == 'list'
    assert r == [-10, -8, -8, -2, -2]


def test_c7_r1():
    # [R1/normal] Zeros misturados com positivos e negativos
    r = rolling_max([0, -1, 0, 3, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0, 3, 3]


def test_c8_r1():
    # [R1/normal] Máximo aparece no início e não é superado depois
    r = rolling_max([9, 1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [9, 9, 9, 9]


def test_c9_r1():
    # [R1/normal] Pico intermediário seguido de valor menor e depois maior
    r = rolling_max([2, 8, 3, 5, 10])
    assert type(r).__name__ == 'list'
    assert r == [2, 8, 8, 8, 10]


def test_c10_r1():
    # [R1/normal] Elemento máximo repetido em posições separadas
    r = rolling_max([4, 9, 1, 9, 2])
    assert type(r).__name__ == 'list'
    assert r == [4, 9, 9, 9, 9]


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento: resultado é a própria lista
    r = rolling_max([42])
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c12_r1():
    # [R1/fronteira] Lista de dois elementos com segundo menor que o primeiro
    r = rolling_max([5, 3])
    assert type(r).__name__ == 'list'
    assert r == [5, 5]


def test_c13_r1():
    # [R1/fronteira] Lista de dois elementos com segundo maior que o primeiro
    r = rolling_max([3, 5])
    assert type(r).__name__ == 'list'
    assert r == [3, 5]


def test_c14_r1():
    # [R1/fronteira] Lista vazia: nenhum máximo a acumular, resultado vazio
    r = rolling_max([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] Zero como único elemento
    r = rolling_max([0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c16_r1():
    # [R1/fronteira] Negativo como único elemento
    r = rolling_max([-1])
    assert type(r).__name__ == 'list'
    assert r == [-1]


def test_c17_r1():
    # [R1/fronteira] Máximo ocorre apenas na última posição
    r = rolling_max([1, 2, 3, 100])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 100]


def test_c18_r1():
    # [R1/fronteira] Dois elementos iguais
    r = rolling_max([6, 6])
    assert type(r).__name__ == 'list'
    assert r == [6, 6]


def test_c22_r1():
    # [R1/normal] Grande valor negativo seguido de positivo pequeno
    r = rolling_max([-100, 1, -50, 0])
    assert type(r).__name__ == 'list'
    assert r == [-100, 1, 1, 1]
