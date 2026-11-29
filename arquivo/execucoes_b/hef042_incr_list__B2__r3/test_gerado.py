"""Testes gerados pela condição B2 (agente v2) para hef042_incr_list."""

import math

import pytest

from alvo import incr_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista simples de inteiros positivos
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lista com valores repetidos, zero e número grande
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
    # [R1/fronteira] Elemento -1 incrementado para 0 (limite entre negativo e zero)
    assert incr_list([-1]) == [0]


def test_c7_r1():
    # [R1/normal] Números negativos são incrementados por 1
    assert incr_list([-5, -10, -3]) == [-4, -9, -2]


def test_c8_r1():
    # [R1/normal] Lista mista de negativos, zero e positivos
    assert incr_list([-2, 0, 2]) == [-1, 1, 3]


def test_c9_r1():
    # [R1/normal] Todos os elementos iguais são incrementados de forma idêntica
    assert incr_list([4, 4, 4, 4]) == [5, 5, 5, 5]


def test_c10_r1():
    # [R1/normal] Elementos repetidos mantêm sua quantidade e ordem
    assert incr_list([1, 1, 2, 2, 1]) == [2, 2, 3, 3, 2]


def test_c11_r1():
    # [R1/normal] Ordem dos elementos é preservada (lista decrescente)
    assert incr_list([9, 8, 7, 6]) == [10, 9, 8, 7]


def test_c12_r1():
    # [R1/normal] Inteiros grandes são incrementados corretamente
    assert incr_list([999999, 1000000]) == [1000000, 1000001]


def test_c13_r1():
    # [R1/fronteira] Inteiro muito grande (além de 64 bits) é incrementado sem overflow
    assert incr_list([10**30]) == [10**30 + 1]


def test_c14_r1():
    # [R1/normal] Valores reais são incrementados por 1
    assert incr_list([1.5, 2.25, -0.5]) == [2.5, 3.25, 0.5]


def test_c15_r1():
    # [R1/fronteira] Float zero é incrementado para 1.0
    assert incr_list([0.0]) == [1.0]


def test_c16_r1():
    # [R1/normal] Lista longa com 100 inteiros consecutivos de 0 a 99 é incrementada elemento a elemento
    assert incr_list([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99]) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100]


def test_c17_r1():
    # [R1/normal] A função devolve uma nova lista (entrada original não é alterada em termos de valores retornados)
    assert incr_list([10, 20]) == [11, 21]


def test_c18_r1():
    # [R1/normal] Mistura de inteiros e floats na mesma lista
    assert incr_list([1, 2.5, 3]) == [2, 3.5, 4]


def test_c19_r1():
    # [R1/invalida] Entrada que não é lista (inteiro) não é suportada pela função
    with pytest.raises(TypeError):
        incr_list(5)


def test_c20_r1():
    # [R1/invalida] Lista contendo elemento não numérico (string) não pode ser incrementada por 1
    with pytest.raises(TypeError):
        incr_list(['a', 1])


def test_c21_r1():
    # [R1/invalida] Entrada None não é uma lista
    with pytest.raises(TypeError):
        incr_list(None)
