"""Testes gerados pela condição B (agente) para hef163_generate_integers."""

import math

import pytest

from alvo import generate_integers


def test_c1_r1():
    # [R1/normal] Intervalo crescente (a<b) retorna os dígitos pares em ordem crescente, exemplo da docstring
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_c2_r1():
    # [R1/normal] Argumentos invertidos (a>b) produzem o mesmo resultado, exemplo da docstring
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_c3_r1():
    # [R1/normal] Intervalo sem dígitos pares (apenas 11 a 13 ou 10 a 14 em dígitos únicos) retorna lista vazia, exemplo da docstring
    assert generate_integers(10, 14) == []


def test_c4_r1():
    # [R1/normal] Intervalo contendo apenas um dígito par retorna esse dígito
    assert generate_integers(4, 4) == [4]


def test_c5_r1():
    # [R1/fronteira] Mesmo valor ímpar nos dois extremos resulta em lista vazia
    assert generate_integers(3, 3) == []


def test_c6_r1():
    # [R1/fronteira] Limites inclusivos: a e b pares entram no resultado quando são dígitos
    assert generate_integers(2, 2) == [2]


def test_c7_r1():
    # [R1/fronteira] Limite superior 9 e inferior 1: somente dígitos pares entre eles são retornados
    assert generate_integers(1, 9) == [2, 4, 6, 8]


def test_c8_r1():
    # [R1/fronteira] Inversão de argumentos com extremos ímpares e pares, ordem ascendente preservada
    assert generate_integers(9, 1) == [2, 4, 6, 8]
