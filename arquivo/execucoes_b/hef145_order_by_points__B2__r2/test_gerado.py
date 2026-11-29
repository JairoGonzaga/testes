"""Testes gerados pela condição B2 (agente v2) para hef145_order_by_points."""

import math

import pytest

from alvo import order_by_points


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena pela soma dos dígitos, empates pela ordem original
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_c2_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert order_by_points([]) == []


def test_c3_r1():
    # [R1/normal] Lista com um único elemento permanece igual
    assert order_by_points([7]) == [7]


def test_c4_r1():
    # [R1/normal] Números já em ordem crescente de soma de dígitos permanecem na mesma ordem
    assert order_by_points([1, 2, 3, 10, 20]) == [1, 2, 3, 10, 20]


def test_c5_r1():
    # [R1/normal] Ordenação decrescente de entrada é reordenada pela soma dos dígitos
    assert order_by_points([30, 20, 10]) == [10, 20, 30]


def test_c6_r1():
    # [R1/normal] Empate de soma dos dígitos preserva a ordem original entre itens equivalentes
    assert order_by_points([12, 21, 3]) == [12, 21, 3]


def test_c7_r1():
    # [R1/normal] Empate com ordem original invertida em relação ao valor preserva índice original
    assert order_by_points([21, 12]) == [21, 12]


def test_c8_r1():
    # [R1/normal] Números negativos são avaliados pela soma dos dígitos de seu valor absoluto
    assert order_by_points([-5, 2, -3]) == [2, -3, -5]


def test_c9_r1():
    # [R1/normal] Negativos e positivos com mesma soma de dígitos mantêm ordem original
    assert order_by_points([-4, 4]) == [-4, 4]


def test_c10_r1():
    # [R1/normal] Zero tem soma de dígitos 0 e vem primeiro
    assert order_by_points([5, 0, 3]) == [0, 3, 5]


def test_c11_r1():
    # [R1/normal] Vários zeros e empates de soma zero preservam ordem original
    assert order_by_points([0, 0, 0]) == [0, 0, 0]


def test_c12_r1():
    # [R1/normal] Duplicatas são tratadas como itens separados e ordenadas por soma
    assert order_by_points([9, 1, 9, 1]) == [1, 1, 9, 9]


def test_c13_r1():
    # [R1/normal] Números multidígitos são comparados pela soma de todos os dígitos
    assert order_by_points([99, 100, 19]) == [100, 19, 99]


def test_c14_r1():
    # [R1/normal] Todos os itens com mesma soma de dígitos preservam a ordem original
    assert order_by_points([16, 61, 25, 52, 43]) == [16, 61, 25, 52, 43]


def test_c15_r1():
    # [R1/normal] Ordenação combinada de negativos e positivos com somas distintas
    assert order_by_points([-10, 3, -2, 15]) == [-10, -2, 3, 15]


def test_c16_r1():
    # [R1/normal] Valor de um único dígito negativo com soma maior que positivo menor
    assert order_by_points([-9, 8]) == [8, -9]


def test_c17_r1():
    # [R1/normal] Lista com números grandes ordenada pela soma dos dígitos
    assert order_by_points([999, 1000000, 111]) == [1000000, 111, 999]


def test_c18_r1():
    # [R1/fronteira] Inteiro muito grande (10**30) é suportado e ordenado pela soma dos dígitos
    assert order_by_points([10**30, 2]) == [2, 10**30]


def test_c19_r1():
    # [R1/fronteira] Par de valores com mesma soma nos extremos de sinal mantém ordem original
    assert order_by_points([-1, 1, -10, 10]) == [-1, 1, -10, 10]


def test_c20_r1():
    # [R1/fronteira] Limite entre somas 9 e 10: 9 vem antes de 10 independentemente do sinal
    assert order_by_points([10, -9]) == [-9, 10]


def test_c21_r1():
    # [R1/invalida] Entrada que não é lista (inteiro) deve gerar erro de tipo
    with pytest.raises(TypeError):
        order_by_points(5)


def test_c22_r1():
    # [R1/invalida] Entrada None não é uma lista de inteiros e deve gerar erro
    with pytest.raises(TypeError):
        order_by_points(None)
