"""Testes gerados pela condição B2 (agente v2) para hef145_order_by_points."""

import math

import pytest

from alvo import order_by_points


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena pela soma dos dígitos, com números negativos usando os dígitos do módulo, e desempata pela ordem original
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_c2_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert order_by_points([]) == []


def test_c3_r1():
    # [R1/normal] Lista com um único elemento devolve o mesmo elemento
    assert order_by_points([7]) == [7]


def test_c4_r1():
    # [R1/normal] Ordenação crescente simples por soma de dígitos de números positivos
    assert order_by_points([56, 14, 3, 100]) == [100, 3, 14, 56]


def test_c5_r1():
    # [R1/normal] Números negativos são ordenados pela soma dos dígitos de seu valor absoluto
    assert order_by_points([-30, -2, -15]) == [-2, -15, -30]


def test_c6_r1():
    # [R1/normal] Mistura de positivos e negativos com somas de dígitos distintas
    assert order_by_points([-9, 8, -7, 6]) == [6, 8, -7, -9]


def test_c7_r1():
    # [R1/normal] Empate de soma de dígitos: a ordem original deve ser preservada (estabilidade)
    assert order_by_points([12, 21, 3, 30]) == [3, 12, 21, 30]


def test_c8_r1():
    # [R1/normal] Empate de soma entre positivo e negativo: prevalece a ordem original
    assert order_by_points([-5, 5]) == [-5, 5]


def test_c9_r1():
    # [R1/normal] Empate de soma com inversão da ordem original: ambos mantêm a posição relativa original
    assert order_by_points([5, -5]) == [5, -5]


def test_c10_r1():
    # [R1/normal] Todos os elementos com a mesma soma de dígitos mantêm a ordem original
    assert order_by_points([3, 30, 12, 21, -111]) == [3, 30, 12, 21, -111]


def test_c11_r1():
    # [R1/fronteira] Zero tem soma de dígitos 0 e deve vir primeiro
    assert order_by_points([1, 0, -1]) == [0, 1, -1]


def test_c12_r1():
    # [R1/fronteira] Zero e negativos: 0 é o menor valor de soma possível
    assert order_by_points([-10, 0, 10]) == [0, -10, 10]


def test_c13_r1():
    # [R1/fronteira] Lista com apenas zeros preserva a ordem original
    assert order_by_points([0, 0, 0]) == [0, 0, 0]


def test_c14_r1():
    # [R1/fronteira] Inteiro grande com muitos dígitos é ordenado pela soma de seus dígitos
    assert order_by_points([10**30, 9, 1]) == [10**30, 1, 9]


def test_c15_r1():
    # [R1/fronteira] Inteiro grande negativo: a soma usa o valor absoluto dos dígitos
    assert order_by_points([-(10**30), 2]) == [2, -(10**30)]


def test_c16_r1():
    # [R1/normal] Números com somas de dígitos iguais a 9 e 10 ordenados corretamente
    assert order_by_points([19, 91, 10, 9]) == [10, 9, 19, 91]


def test_c17_r1():
    # [R1/normal] Duplicatas são tratadas como elementos independentes e mantêm ordem relativa
    assert order_by_points([11, 2, 11, 2]) == [2, 2, 11, 11]


def test_c18_r1():
    # [R1/normal] Ordenação de lista com vários elementos de somas variadas, incluindo negativos
    assert order_by_points([100, -200, 3, -12, 45, 0, -7]) == [100, -200, 0, 3, -12, -7, 45]


def test_c19_r1():
    # [R1/normal] Lista já ordenada por soma de dígitos permanece inalterada
    assert order_by_points([1, 2, 3, 10, 20]) == [1, 2, 3, 10, 20]


def test_c20_r1():
    # [R1/normal] Lista em ordem inversa de soma de dígitos é reordenada corretamente
    assert order_by_points([99, 50, 10, 1]) == [1, 10, 50, 99]


def test_c21_r1():
    # [R1/normal] Entrada com um único negativo de dígito único
    assert order_by_points([-3]) == [-3]


def test_c22_r1():
    # [R1/normal] Empate entre negativo com dígitos reordenados e positivo: ordem original preservada
    assert order_by_points([-21, 12, 3]) == [3, -21, 12]
