"""Testes gerados pela condição B (agente) para hef120_maximum."""

import math

import pytest

from alvo import maximum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: retorna os k maiores valores em ordem crescente
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: valores repetidos são mantidos na contagem dos k maiores
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: k=1 retorna apenas o maior elemento como lista de tamanho 1
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_c4_r1():
    # [R1/fronteira] k igual a zero (limite inferior de R1 nota 3) deve retornar lista vazia
    assert maximum([1, 2, 3], 0) == []


def test_c5_r1():
    # [R1/fronteira] k igual a len(arr) (limite superior de R1 nota 3) deve retornar o array inteiro ordenado
    assert maximum([5, -1, 3], 3) == [-1, 3, 5]


def test_c6_r1():
    # [R1/fronteira] Array de tamanho mínimo (1 elemento) com k=1 retorna o próprio elemento
    assert maximum([7], 1) == [7]


def test_c7_r1():
    # [R1/fronteira] Elementos nos limites do domínio [-1000, 1000] são tratados corretamente
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_c8_r1():
    # [R1/normal] Todos os elementos iguais: retorna k cópias do valor
    assert maximum([9, 9, 9, 9], 3) == [9, 9, 9]


def test_c9_r1():
    # [R1/normal] Array com todos os valores negativos: os k maiores (menos negativos) são retornados ordenados
    assert maximum([-10, -20, -5, -1], 2) == [-5, -1]


def test_c10_r1():
    # [R1/normal] A ordem original do array não altera o resultado, que deve ser sempre ordenado crescentemente
    assert maximum([1, 5, 2, 4, 3], 3) == [3, 4, 5]
