"""Testes gerados pela condição B2 (agente v2) para hef116_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena por quantidade de bits 1 e, empatados, por valor decimal
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 3, 4, 5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com inteiros negativos (listado na docstring; resultado conforme o exemplo fornecido)
    assert sort_array([-2, -3, -4, -5, -6]) == [-6, -5, -4, -3, -2]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com zero incluído: 0 tem zero bits 1 e deve vir primeiro
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 3, 4]


def test_c4_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert sort_array([]) == []


def test_c5_r1():
    # [R1/normal] Elemento único devolve a mesma lista
    assert sort_array([7]) == [7]


def test_c6_r1():
    # [R1/normal] Lista já ordenada pela regra permanece igual
    assert sort_array([0, 1, 2, 4, 8]) == [0, 1, 2, 4, 8]


def test_c7_r1():
    # [R1/normal] Lista em ordem inversa à regra é reordenada corretamente
    assert sort_array([15, 7, 3, 1, 0]) == [0, 1, 3, 7, 15]


def test_c8_r1():
    # [R1/normal] Desempate por valor decimal entre números com 1 bit 1 (1, 2, 4, 8)
    assert sort_array([8, 4, 2, 1]) == [1, 2, 4, 8]


def test_c9_r1():
    # [R1/normal] Desempate por valor decimal entre números com 2 bits 1 (3, 5, 6, 9, 10, 12)
    assert sort_array([12, 10, 9, 6, 5, 3]) == [3, 5, 6, 9, 10, 12]


def test_c10_r1():
    # [R1/normal] Ordenação primária por popcount: 7 (3 bits) vem depois de 8 (1 bit) e de 3 (2 bits)
    assert sort_array([7, 8, 3]) == [8, 3, 7]


def test_c11_r1():
    # [R1/normal] Valores repetidos são mantidos e agrupados pela regra
    assert sort_array([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_c12_r1():
    # [R1/normal] Vários grupos de popcount misturados em ordem aleatória
    assert sort_array([31, 16, 15, 4, 2, 1, 0]) == [0, 1, 2, 4, 16, 15, 31]


def test_c13_r1():
    # [R1/fronteira] Fronteira inferior: 0 é o menor valor possível e deve ser o primeiro
    assert sort_array([5, 0]) == [0, 5]


def test_c14_r1():
    # [R1/fronteira] Fronteira de potência de dois: 2^k tem um único bit 1 e vem antes de números com dois bits
    assert sort_array([1024, 3, 512]) == [512, 1024, 3]


def test_c15_r1():
    # [R1/fronteira] Valores grandes: 2^30-1 tem 30 bits 1 e deve vir por último frente a 2^30
    assert sort_array([1073741823, 1073741824]) == [1073741824, 1073741823]


def test_c16_r1():
    # [R1/fronteira] Dois valores de mesmo popcount e diferença mínima (1 e 2) ordenados por decimal
    assert sort_array([2, 1]) == [1, 2]


def test_c17_r1():
    # [R1/normal] Lista com apenas zeros permanece igual
    assert sort_array([0, 0, 0]) == [0, 0, 0]


def test_c18_r1():
    # [R1/normal] Lista com apenas o mesmo valor repetido permanece igual
    assert sort_array([6, 6, 6]) == [6, 6, 6]


def test_c19_r1():
    # [R1/normal] Números com popcount 4 (15, 23, 27) ordenados por decimal dentro do grupo, após grupos de popcount menor
    assert sort_array([27, 15, 23, 1]) == [1, 15, 23, 27]


def test_c20_r1():
    # [R1/invalida] Entrada que não é lista: a função não aceita None
    with pytest.raises(TypeError):
        sort_array(None)


def test_c21_r1():
    # [R1/invalida] Entrada que não é lista: inteiro isolado não é um array
    with pytest.raises(TypeError):
        sort_array(5)
