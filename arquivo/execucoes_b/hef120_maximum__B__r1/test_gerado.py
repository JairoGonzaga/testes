"""Testes gerados pela condição B (agente) para hef120_maximum."""

import math

import pytest

from alvo import maximum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: retorna os k maiores valores em ordem crescente
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: valores repetidos são mantidos na saída
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_c3_r1():
    # [R1/normal] Exemplo 3 da especificação: k=1 retorna apenas o maior elemento
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_c4_r1():
    # [R1/normal] Saída deve estar ordenada crescentemente mesmo quando a entrada está em ordem decrescente
    assert maximum([9, 7, 5, 3, 1], 3) == [5, 7, 9]


def test_c5_r1():
    # [R1/normal] Saída com k igual ao tamanho do array deve retornar o array inteiro ordenado
    assert maximum([3, -1, 2], 3) == [-1, 2, 3]


def test_c6_r1():
    # [R1/fronteira] Com k=0 a saída deve ser uma lista vazia (limite inferior de k)
    assert maximum([1, 2, 3], 0) == []


def test_c7_r1():
    # [R1/fronteira] Array de um único elemento com k=1 retorna esse elemento
    assert maximum([-1000], 1) == [-1000]


def test_c8_r1():
    # [R1/fronteira] Elementos nos limites extremos do intervalo [-1000, 1000] são tratados corretamente
    assert maximum([1000, -1000, 0], 2) == [0, 1000]
