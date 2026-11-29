"""Testes gerados pela condição B2 (agente v2) para hef009_rolling_max."""

import math

import pytest

from alvo import rolling_max


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: máximo acumulado com valores que sobem e descem
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_c2_r1():
    # [R1/normal] Lista com um único elemento devolve esse próprio elemento
    assert rolling_max([5]) == [5]


def test_c3_r1():
    # [R1/normal] Sequência estritamente crescente: o máximo acumulado é o próprio elemento em cada posição
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_c4_r1():
    # [R1/normal] Sequência estritamente decrescente: o máximo acumulado permanece no primeiro elemento
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_c5_r1():
    # [R1/normal] Todos os elementos iguais: o máximo acumulado é constante
    assert rolling_max([7, 7, 7, 7]) == [7, 7, 7, 7]


def test_c6_r1():
    # [R1/normal] Máximo no início seguido de valores menores: o máximo se mantém
    assert rolling_max([10, 1, 2, 3]) == [10, 10, 10, 10]


def test_c7_r1():
    # [R1/normal] Máximo no fim: a saída só muda na última posição
    assert rolling_max([1, 1, 1, 9]) == [1, 1, 1, 9]


def test_c8_r1():
    # [R1/normal] Valores negativos: o máximo acumulado respeita a ordem numérica
    assert rolling_max([-3, -1, -2, -5, 0]) == [-3, -1, -1, -1, 0]


def test_c9_r1():
    # [R1/normal] Mistura de negativos e positivos com zero
    assert rolling_max([-1, 0, -2, 3, -4]) == [-1, 0, 0, 3, 3]


def test_c10_r1():
    # [R1/normal] Duas posições, segundo maior: a saída acompanha o maior até o momento
    assert rolling_max([2, 8]) == [2, 8]


def test_c11_r1():
    # [R1/normal] Duas posições, segundo menor: o máximo permanece no primeiro
    assert rolling_max([8, 2]) == [8, 8]


def test_c12_r1():
    # [R1/normal] Pico intermediário seguido de queda e nova subida acima do pico
    assert rolling_max([3, 9, 4, 6, 12, 1]) == [3, 9, 9, 9, 12, 12]


def test_c13_r1():
    # [R1/normal] Zeros repetidos: o máximo acumulado é zero em todas as posições
    assert rolling_max([0, 0, 0]) == [0, 0, 0]


def test_c14_r1():
    # [R1/normal] Valores grandes: o máximo acumulado funciona com inteiros grandes
    assert rolling_max([1000000, 999999, 1000001]) == [1000000, 1000000, 1000001]


def test_c15_r1():
    # [R1/normal] Valores muito grandes (além de 64 bits) em Python
    assert rolling_max([10**30, 5, 10**31]) == [10**30, 10**30, 10**31]


def test_c16_r1():
    # [R1/normal] Padrão alternado de altos e baixos com novos máximos sucessivos
    assert rolling_max([1, 10, 2, 20, 3, 30]) == [1, 10, 10, 20, 20, 30]


def test_c17_r1():
    # [R1/normal] Máximo repetido no meio não altera o resultado acumulado
    assert rolling_max([4, 6, 6, 2, 6]) == [4, 6, 6, 6, 6]


def test_c18_r1():
    # [R1/fronteira] Lista vazia: sem elementos, resultado vazio
    assert rolling_max([]) == []


def test_c19_r1():
    # [R1/fronteira] Duas posições com valores iguais
    assert rolling_max([4, 4]) == [4, 4]


def test_c20_r1():
    # [R1/fronteira] Comprimento da saída é igual ao da entrada
    assert rolling_max([3, 1, 4, 1, 5, 9, 2, 6]) == [3, 3, 4, 4, 5, 9, 9, 9]


def test_c21_r1():
    # [R1/invalida] Entrada None não é uma lista de inteiros
    with pytest.raises(TypeError):
        rolling_max(None)
