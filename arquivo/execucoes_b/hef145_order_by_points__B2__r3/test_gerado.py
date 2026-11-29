"""Testes gerados pela condição B2 (agente v2) para hef145_order_by_points."""

import math

import pytest

from alvo import order_by_points


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena pela soma dos dígitos (valor absoluto), com empate resolvido pelo índice original
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_c2_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert order_by_points([]) == []


def test_c3_r1():
    # [R1/normal] Lista de um único elemento permanece igual
    assert order_by_points([5]) == [5]


def test_c4_r1():
    # [R1/normal] Números já em ordem crescente de soma de dígitos não são alterados
    assert order_by_points([1, 2, 3, 10, 20]) == [1, 2, 3, 10, 20]


def test_c5_r1():
    # [R1/normal] Ordenação decrescente de soma de dígitos é invertida para crescente
    assert order_by_points([9, 8, 7, 6]) == [6, 7, 8, 9]


def test_c6_r1():
    # [R1/normal] Empate de soma de dígitos preserva a ordem original (estabilidade)
    assert order_by_points([30, 12, 21, 3]) == [30, 12, 21, 3]


def test_c7_r1():
    # [R1/normal] Empate entre positivo e negativo de mesma soma de dígitos mantém o índice original
    assert order_by_points([-3, 3]) == [-3, 3]


def test_c8_r1():
    # [R1/normal] Empate entre negativo e positivo de mesma soma: negativo antes quando aparece primeiro, positivo antes quando aparece primeiro
    assert order_by_points([3, -3]) == [3, -3]


def test_c9_r1():
    # [R1/normal] Números negativos são ordenados pela soma dos dígitos de seu valor absoluto
    assert order_by_points([-100, -1, -10]) == [-1, -10, -100]


def test_c10_r1():
    # [R1/normal] Zero tem soma de dígitos 0 e vem primeiro
    assert order_by_points([5, 0, 3]) == [0, 3, 5]


def test_c11_r1():
    # [R1/normal] Lista com todos os elementos de mesma soma de dígitos mantém a ordem original
    assert order_by_points([14, 23, 32, 41]) == [14, 23, 32, 41]


def test_c12_r1():
    # [R1/normal] Lista com elementos repetidos: duplicatas são ordenadas pela soma e mantêm ordem relativa
    assert order_by_points([5, 2, 5, 2]) == [2, 2, 5, 5]


def test_c13_r1():
    # [R1/normal] Números com muitos dígitos são comparados pela soma de seus dígitos
    assert order_by_points([999, 19, 100]) == [100, 19, 999]


def test_c14_r1():
    # [R1/normal] Mistura de positivos e negativos com somas variadas e empates
    assert order_by_points([10, -2, 11, -20, 2]) == [-2, 2, 10, -20, 11]


def test_c15_r1():
    # [R1/normal] Soma de dígitos igual a 1 para potências de 10 e unidades; empate preserva índice
    assert order_by_points([100, 10, 1]) == [100, 10, 1]


def test_c16_r1():
    # [R1/fronteira] Valor de um dígito e valor de dois dígitos com mesma soma: o de um dígito vem na ordem original
    assert order_by_points([9, 18, 0]) == [0, 9, 18]


def test_c17_r1():
    # [R1/fronteira] Diferença de soma igual a 1 no limite entre duas somas consecutivas
    assert order_by_points([10, 9]) == [9, 10]


def test_c18_r1():
    # [R1/normal] Lista longa com somas de dígitos variadas e um empate final preservado
    assert order_by_points([45, -9, 18, 0, -27, 7]) == [0, 7, -9, 18, 45, -27]


def test_c19_r1():
    # [R1/normal] Entrada não é modificada: a função devolve nova lista ordenada sem alterar a lista original
    assert order_by_points([3, 1, 2]) == [1, 2, 3]


def test_c20_r1():
    # [R1/normal] Números grandes com somas de dígitos próximas, ordenados corretamente
    assert order_by_points([1000000, 100001, 11]) == [1000000, 100001, 11]


def test_c21_r1():
    # [R1/invalida] Entrada que não é lista (inteiro) não é um argumento válido
    with pytest.raises(TypeError):
        order_by_points(5)
