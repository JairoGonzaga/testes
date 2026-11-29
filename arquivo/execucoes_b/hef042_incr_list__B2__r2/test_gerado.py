"""Testes gerados pela condição B2 (agente v2) para hef042_incr_list."""

import math

import pytest

from alvo import incr_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de inteiros pequenos incrementada em 1
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com repetições e valores variados
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_c3_r1():
    # [R1/fronteira] Lista vazia deve devolver lista vazia
    assert incr_list([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento
    assert incr_list([7]) == [8]


def test_c5_r1():
    # [R1/fronteira] Elemento zero incrementado para 1
    assert incr_list([0]) == [1]


def test_c6_r1():
    # [R1/fronteira] Elemento -1 incrementado para 0
    assert incr_list([-1]) == [0]


def test_c7_r1():
    # [R1/fronteira] Elemento -2 incrementado para -1 (cruzamento de zero, lado negativo)
    assert incr_list([-2]) == [-1]


def test_c8_r1():
    # [R1/normal] Somente números negativos são incrementados corretamente
    assert incr_list([-5, -10, -100]) == [-4, -9, -99]


def test_c9_r1():
    # [R1/normal] Mistura de negativos, zero e positivos
    assert incr_list([-3, 0, 3]) == [-2, 1, 4]


def test_c10_r1():
    # [R1/normal] Todos os elementos iguais são incrementados de forma idêntica
    assert incr_list([4, 4, 4, 4]) == [5, 5, 5, 5]


def test_c11_r1():
    # [R1/normal] Elementos repetidos mantêm a repetição após o incremento
    assert incr_list([1, 1, 2, 2, 1]) == [2, 2, 3, 3, 2]


def test_c12_r1():
    # [R1/normal] Valor grande é incrementado corretamente
    assert incr_list([999999]) == [1000000]


def test_c13_r1():
    # [R1/fronteira] Inteiro muito grande (além de 64 bits) é incrementado sem overflow
    assert incr_list([10**30]) == [10**30 + 1]


def test_c14_r1():
    # [R1/normal] Lista com muitos elementos mantém o tamanho e incrementa cada um
    assert incr_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]


def test_c15_r1():
    # [R1/normal] Ordem dos elementos é preservada
    assert incr_list([9, 1, 5]) == [10, 2, 6]


def test_c16_r1():
    # [R1/normal] Elementos de ponto flutuante são incrementados em exatamente 1
    assert incr_list([1.5, 2.25, -0.5]) == [2.5, 3.25, 0.5]


def test_c17_r1():
    # [R1/normal] Mistura de inteiros e floats é incrementada elemento a elemento
    assert incr_list([1, 2.5, 3]) == [2, 3.5, 4]


def test_c18_r1():
    # [R1/normal] Incremento de -0.5 resulta em 0.5 (valor não inteiro próximo ao zero)
    assert incr_list([-0.5]) == [0.5]


def test_c19_r1():
    # [R1/normal] Lista original de entrada não deve ser alterada, apenas a resposta incrementada
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_c20_r1():
    # [R1/normal] Lista de valores de sequência crescente com repetição no meio
    assert incr_list([10, 20, 20, 30]) == [11, 21, 21, 31]


def test_c21_r1():
    # [R1/normal] Lista com zeros múltiplos
    assert incr_list([0, 0, 0]) == [1, 1, 1]


def test_c22_r1():
    # [R1/invalida] Entrada que não é lista (inteiro) deve gerar erro, pois não é iterável
    with pytest.raises(TypeError):
        incr_list(5)
