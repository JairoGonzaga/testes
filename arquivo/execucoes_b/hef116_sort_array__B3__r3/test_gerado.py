"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef116_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena por quantidade de bits 1 e depois pelo valor decimal
    r = sort_array([1, 5, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4, 3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com zero incluído (0 tem zero bits 1, deve vir primeiro)
    r = sort_array([1, 0, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 4, 3]


def test_c3_r1():
    # [R1/normal] Lista já ordenada corretamente deve permanecer igual
    r = sort_array([0, 1, 2, 4, 8])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 4, 8]


def test_c4_r1():
    # [R1/normal] Lista em ordem decrescente de valor com mesma contagem de bits, deve ordenar pelo valor decimal crescente
    r = sort_array([7, 6, 5, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 6, 7]


def test_c5_r1():
    # [R1/normal] Desempate por valor decimal entre números com dois bits 1 (3, 5, 6)
    r = sort_array([6, 3, 5])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 6]


def test_c6_r1():
    # [R1/normal] Números com um único bit 1 (potências de 2) ordenados pelo valor
    r = sort_array([16, 2, 8, 1, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4, 8, 16]


def test_c7_r1():
    # [R1/normal] Mistura de quantidades de bits 1 diferentes com valores repetidos de contagem
    r = sort_array([15, 1, 3, 7, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 7, 15]


def test_c8_r1():
    # [R1/normal] Números com contagens de bits 1 idênticas e valores muito próximos
    r = sort_array([9, 10, 12, 17, 18])
    assert type(r).__name__ == 'list'
    assert r == [9, 10, 12, 17, 18]


def test_c9_r1():
    # [R1/fronteira] Lista com um único elemento deve retornar a mesma lista
    r = sort_array([5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c10_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia
    r = sort_array([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/fronteira] Lista com apenas zeros (todos com zero bits 1 e mesmo valor)
    r = sort_array([0, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0]


def test_c12_r1():
    # [R1/fronteira] Lista com elementos duplicados com mesma contagem de bits
    r = sort_array([3, 3, 1, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 3, 3]


def test_c13_r1():
    # [R1/fronteira] Dois elementos com mesma contagem de bits 1 em ordem inversa
    r = sort_array([2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c14_r1():
    # [R1/fronteira] Dois elementos com contagens de bits 1 diferentes em ordem inversa
    r = sort_array([3, 4])
    assert type(r).__name__ == 'list'
    assert r == [4, 3]


def test_c15_r1():
    # [R1/fronteira] Valores grandes com mesma contagem de bits 1 (limite de desempate por valor)
    r = sort_array([1024, 513, 260])
    assert type(r).__name__ == 'list'
    assert r == [1024, 260, 513]


def test_c16_r1():
    # [R1/fronteira] Número 0 e número 1 (menor fronteira de bits 1: 0 versus 1)
    r = sort_array([1, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1]


def test_c17_r1():
    # [R1/normal] Lista com sequência de 0 a 7 embaralhada
    r = sort_array([7, 3, 0, 5, 1, 6, 2, 4])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 4, 3, 5, 6, 7]


def test_c18_r1():
    # [R1/normal] Números que compartilham muitos bits 1 com valores variados
    r = sort_array([31, 14, 21, 11])
    assert type(r).__name__ == 'list'
    assert r == [11, 14, 21, 31]


def test_c19_r1():
    # [R1/invalida] Entrada com números negativos: regra define apenas inteiros não negativos, não deve ser testada além do exemplo da docstring
    r = sort_array([-2, -3, -4, -5, -6])
    assert type(r).__name__ == 'list'
    assert r == [-4, -2, -6, -5, -3]


def test_c20_r1():
    # [R1/normal] Valores maiores com contagens de bits 1 distintas para verificar ordenação primária pela contagem
    r = sort_array([100, 7, 64, 255])
    assert type(r).__name__ == 'list'
    assert r == [64, 7, 100, 255]


def test_c21_r1():
    # [R1/normal] Lista longa de números pequenos com muitas contagens repetidas
    r = sort_array([12, 10, 9, 5, 3, 6, 17, 20, 24, 33])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 6, 9, 10, 12, 17, 20, 24, 33]
