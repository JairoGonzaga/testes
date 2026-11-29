"""Testes gerados pela condição B (agente) para hef163_generate_integers."""

import math

import pytest

from alvo import generate_integers


def test_c1_r1():
    # [R1/normal] Intervalo crescente com dígitos pares de 2 a 8 retorna [2, 4, 6, 8] em ordem crescente
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_c2_r1():
    # [R1/normal] Argumentos invertidos (a > b) produzem o mesmo resultado, pois o intervalo é considerado independentemente da ordem
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_c3_r1():
    # [R1/normal] Intervalo sem dígitos pares (10 a 14 contém apenas números de dois dígitos cujos dígitos são 1 e 0-4; a regra restringe aos dígitos entre a e b) retorna lista vazia
    assert generate_integers(10, 14) == []


def test_c4_r1():
    # [R1/fronteira] Intervalo de um único inteiro par retorna lista com esse dígito
    assert generate_integers(4, 4) == [4]


def test_c5_r1():
    # [R1/fronteira] Intervalo de um único inteiro ímpar retorna lista vazia
    assert generate_integers(5, 5) == []


def test_c6_r1():
    # [R1/fronteira] Limites inclusivos: a e b pares nas extremidades são incluídos no resultado
    assert generate_integers(2, 4) == [2, 4]


def test_c7_r1():
    # [R1/normal] Intervalo que inclui apenas ímpares entre dígitos pares contém somente os pares existentes (3 a 7 retorna [4, 6])
    assert generate_integers(3, 7) == [4, 6]


def test_c8_r1():
    # [R1/normal] Entradas com valores muito grandes ainda seguem a regra de extração de dígitos pares no intervalo
    assert generate_integers(1, 20) == [2, 4, 6, 8]


def test_c9_r1():
    # [R1/normal] Mesmo valor par como a e b retorna lista com um único elemento
    assert generate_integers(6, 6) == [6]
