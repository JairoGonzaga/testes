"""Testes gerados pela condição B (agente) para hef116_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena por quantidade de bits 1 e, em empate, pelo valor decimal (1 e 2 têm um bit; 3 e 5 têm dois bits; 4 tem um bit)
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 4, 3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com ordenação por valor decimal quando há mesma quantidade de bits 1 (0 tem zero bits; 1, 2 e 4 têm um bit; 3 tem dois)
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 4, 3]


def test_c3_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia
    assert sort_array([]) == []


def test_c4_r1():
    # [R1/normal] Elemento único deve permanecer igual
    assert sort_array([7]) == [7]


def test_c5_r1():
    # [R1/normal] Números com a mesma quantidade de bits 1 devem ser ordenados pelo valor decimal (3=0b11, 5=0b101, 6=0b110 têm dois bits)
    assert sort_array([6, 5, 3]) == [3, 5, 6]


def test_c6_r1():
    # [R1/normal] Ordenação por número de bits 1 prevalece sobre o valor decimal (1 tem um bit e 8 tem um bit; 7 tem três bits e deve vir por último mesmo sendo menor que 8 em valor não se aplica — verifica que 8 vem a
    assert sort_array([7, 8]) == [8, 7]


def test_c7_r1():
    # [R1/fronteira] Valor zero tem zero bits 1 e deve vir primeiro
    assert sort_array([3, 0, 1]) == [0, 1, 3]


def test_c8_r1():
    # [R1/fronteira] Lista com valores repetidos deve manter as repetições ordenadas
    assert sort_array([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_c9_r1():
    # [R1/fronteira] Valores grandes ordenados pela quantidade de bits 1 e depois pelo valor decimal (2**30 tem um bit; 2**30-1 tem trinta bits)
    assert sort_array([2**30-1, 2**30]) == [2**30, 2**30-1]
