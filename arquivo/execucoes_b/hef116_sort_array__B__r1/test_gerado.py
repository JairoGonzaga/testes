"""Testes gerados pela condição B (agente) para hef116_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena por quantidade de bits 1 e, em empate, pelo valor decimal (1,2,4 têm 1 bit; 3 tem 2; 5 tem 2)
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 4, 3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com zero: 0 tem zero bits 1 e deve vir primeiro
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 4, 3]


def test_c3_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia
    assert sort_array([]) == []


def test_c4_r1():
    # [R1/fronteira] Elemento único deve permanecer inalterado
    assert sort_array([7]) == [7]


def test_c5_r1():
    # [R1/normal] Empate total de bits 1: todos os valores têm um bit 1 (1,2,4,8), ordenação deve ser pelo valor decimal crescente
    assert sort_array([8, 4, 2, 1]) == [1, 2, 4, 8]


def test_c6_r1():
    # [R1/normal] Ordenação primária pela quantidade de bits 1 mesmo quando o valor decimal é menor: 7 (111) deve vir depois de 8 (1000) e 16 (10000)
    assert sort_array([7, 8, 16]) == [8, 16, 7]


def test_c7_r1():
    # [R1/normal] Valores repetidos devem ser preservados e agrupados pela mesma regra
    assert sort_array([3, 3, 1, 1]) == [1, 1, 3, 3]


def test_c8_r1():
    # [R1/fronteira] Valor grande com muitos bits 1 (2**20 - 1 tem 20 bits 1) deve vir após valores com menos bits 1
    assert sort_array([1048575, 1]) == [1, 1048575]


def test_c9_r1():
    # [R1/invalida] A regra restringe a entrada a inteiros não negativos; valores negativos não são cobertos pela regra de ordenação por bits 1
    with pytest.raises(ValueError):
        sort_array([-2, -3, -4, -5, -6])
