"""Testes gerados pela condição B (agente) para hef120_maximum."""

import math

import pytest

from alvo import maximum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: retorna os k maiores elementos ordenados crescentemente
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: elementos repetidos são mantidos na contagem
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: k=1 retorna apenas o maior elemento
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_c4_r1():
    # [R1/normal] Resultado deve estar ordenado mesmo quando a entrada está em ordem decrescente
    assert maximum([5, 4, 3, 2, 1], 3) == [3, 4, 5]


def test_c5_r1():
    # [R1/normal] Entrada já ordenada crescentemente, k menor que o tamanho
    assert maximum([1, 2, 3, 4, 5], 2) == [4, 5]


def test_c6_r1():
    # [R1/normal] Todos os elementos negativos: seleciona os k maiores (menos negativos)
    assert maximum([-10, -5, -7, -1], 2) == [-5, -1]


def test_c7_r1():
    # [R1/normal] Elementos repetidos com k abrangendo todas as ocorrências
    assert maximum([2, 2, 2, 1], 3) == [2, 2, 2]


def test_c8_r1():
    # [R1/fronteira] k = 0 deve retornar lista vazia (limite inferior de k)
    assert maximum([-3, 2, 1], 0) == []


def test_c9_r1():
    # [R1/fronteira] k = len(arr) deve retornar o array inteiro ordenado (limite superior de k)
    assert maximum([3, -1, 2], 3) == [-1, 2, 3]


def test_c10_r1():
    # [R1/fronteira] Array de tamanho 1 com k=1 (menor tamanho permitido de arr)
    assert maximum([7], 1) == [7]


def test_c11_r1():
    # [R1/fronteira] Valores extremos do intervalo [-1000, 1000] são tratados corretamente
    assert maximum([-1000, 1000, 0, 999], 2) == [999, 1000]
