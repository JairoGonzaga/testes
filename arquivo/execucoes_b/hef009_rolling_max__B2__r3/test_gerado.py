"""Testes gerados pela condição B2 (agente v2) para hef009_rolling_max."""

import math

import pytest

from alvo import rolling_max


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: máximo acumulado em sequência mista
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_c2_r1():
    # [R1/normal] Lista com um único elemento devolve esse elemento
    assert rolling_max([5]) == [5]


def test_c3_r1():
    # [R1/normal] Sequência estritamente crescente: cada posição é o próprio elemento
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_c4_r1():
    # [R1/normal] Sequência estritamente decrescente: o máximo acumulado permanece no primeiro elemento
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_c5_r1():
    # [R1/normal] Todos os elementos iguais: o resultado repete o valor
    assert rolling_max([7, 7, 7, 7]) == [7, 7, 7, 7]


def test_c6_r1():
    # [R1/normal] Máximo ocorre no meio e é mantido nas posições seguintes
    assert rolling_max([2, 9, 4, 1, 3]) == [2, 9, 9, 9, 9]


def test_c7_r1():
    # [R1/normal] Valores negativos são tratados corretamente
    assert rolling_max([-3, -1, -2, -5, 0]) == [-3, -1, -1, -1, 0]


def test_c8_r1():
    # [R1/normal] Mistura de negativos e positivos
    assert rolling_max([-10, 5, -2, 8, -1]) == [-10, 5, 5, 8, 8]


def test_c9_r1():
    # [R1/normal] Zero como primeiro elemento seguido de negativos
    assert rolling_max([0, -1, -2]) == [0, 0, 0]


def test_c10_r1():
    # [R1/normal] Novo máximo no último elemento
    assert rolling_max([1, 2, 3, 4, 100]) == [1, 2, 3, 4, 100]


def test_c11_r1():
    # [R1/normal] Máximo inicial não é superado em nenhuma posição posterior
    assert rolling_max([10, 1, 2, 3, 9]) == [10, 10, 10, 10, 10]


def test_c12_r1():
    # [R1/normal] Valores grandes são comparados corretamente
    assert rolling_max([1000000, 999999, 1000001]) == [1000000, 1000000, 1000001]


def test_c13_r1():
    # [R1/normal] Inteiros muito grandes (além de 64 bits) são suportados
    assert rolling_max([10**30, 10**29, 10**31]) == [10**30, 10**30, 10**31]


def test_c14_r1():
    # [R1/normal] Par de elementos com segundo maior
    assert rolling_max([3, 1]) == [3, 3]


def test_c15_r1():
    # [R1/normal] Par de elementos com segundo maior (crescente)
    assert rolling_max([1, 3]) == [1, 3]


def test_c16_r1():
    # [R1/normal] Repetição do máximo no fim não altera o acumulado
    assert rolling_max([4, 2, 4, 4]) == [4, 4, 4, 4]


def test_c17_r1():
    # [R1/normal] Alternância de picos crescentes
    assert rolling_max([1, 5, 2, 6, 3, 7]) == [1, 5, 5, 6, 6, 7]


def test_c18_r1():
    # [R1/normal] Zeros intercalados com valores positivos
    assert rolling_max([0, 0, 1, 0, 2, 0]) == [0, 0, 1, 1, 2, 2]


def test_c19_r1():
    # [R1/fronteira] Lista vazia devolve lista vazia (fronteira de tamanho zero)
    assert rolling_max([]) == []


def test_c20_r1():
    # [R1/fronteira] Comprimento dois com valores iguais
    assert rolling_max([2, 2]) == [2, 2]


def test_c21_r1():
    # [R1/fronteira] Comprimento do resultado coincide com o da entrada
    assert rolling_max([3, 1, 4, 1, 5, 9, 2, 6]) == [3, 3, 4, 4, 5, 9, 9, 9]


def test_c22_r1():
    # [R1/fronteira] Inteiros extremos negativos e positivos no mesmo caso
    assert rolling_max([-1000000, 1000000]) == [-1000000, 1000000]


def test_c23_r1():
    # [R1/invalida] Entrada None não é uma lista de inteiros
    with pytest.raises(TypeError):
        rolling_max(None)


def test_c24_r1():
    # [R1/invalida] Elemento não inteiro (string) na lista
    with pytest.raises(TypeError):
        rolling_max([1, 'a', 3])
