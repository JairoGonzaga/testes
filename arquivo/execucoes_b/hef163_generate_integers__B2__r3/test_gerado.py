"""Testes gerados pela condição B2 (agente v2) para hef163_generate_integers."""

import math

import pytest

from alvo import generate_integers


def test_c1_r1():
    # [R1/normal] Intervalo crescente com dígitos pares 2,4,6,8 retorna os pares em ordem crescente
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_c2_r1():
    # [R1/normal] Argumentos invertidos (a > b) produzem o mesmo resultado, em ordem crescente
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_c3_r1():
    # [R1/normal] Intervalo fora dos dígitos (10 a 14) não contém dígitos pares, retorna lista vazia
    assert generate_integers(10, 14) == []


def test_c4_r1():
    # [R1/normal] Intervalo de um único dígito par retorna apenas esse dígito
    assert generate_integers(4, 4) == [4]


def test_c5_r1():
    # [R1/normal] Intervalo de um único dígito ímpar retorna lista vazia
    assert generate_integers(3, 3) == []


def test_c6_r1():
    # [R1/normal] Intervalo 1 a 9 retorna todos os dígitos pares de 1 a 9
    assert generate_integers(1, 9) == [2, 4, 6, 8]


def test_c7_r1():
    # [R1/normal] Intervalo 1 a 10 inclui apenas os dígitos pares 2,4,6,8 (10 não é dígito)
    assert generate_integers(1, 10) == [2, 4, 6, 8]


def test_c8_r1():
    # [R1/normal] Intervalo 3 a 7 retorna pares 4 e 6 em ordem crescente
    assert generate_integers(3, 7) == [4, 6]


def test_c9_r1():
    # [R1/normal] Argumentos invertidos no intervalo 3 a 7 (7, 3) retornam [4, 6]
    assert generate_integers(7, 3) == [4, 6]


def test_c10_r1():
    # [R1/normal] Intervalo 5 a 5 com dígito ímpar retorna lista vazia
    assert generate_integers(5, 5) == []


def test_c11_r1():
    # [R1/normal] Intervalo 2 a 3 contém apenas o par 2
    assert generate_integers(2, 3) == [2]


def test_c12_r1():
    # [R1/normal] Intervalo 7 a 9 contém apenas o par 8
    assert generate_integers(7, 9) == [8]


def test_c13_r1():
    # [R1/normal] Intervalo 0 a 3 contém 0 e 2 (0 é dígito par)
    assert generate_integers(0, 3) == [0, 2]


def test_c14_r1():
    # [R1/normal] Intervalo 6 a 6 com dígito par retorna o próprio dígito
    assert generate_integers(6, 6) == [6]


def test_c15_r1():
    # [R1/normal] Intervalo 9 a 12 não contém dígitos pares (apenas 9 ímpar, 10,11,12 não são dígitos)
    assert generate_integers(9, 12) == []


def test_c16_r1():
    # [R1/fronteira] Limite inferior: intervalo começa exatamente em 2 e termina em 2
    assert generate_integers(2, 2) == [2]


def test_c17_r1():
    # [R1/fronteira] Limite superior: intervalo começa em 8 e termina em 8
    assert generate_integers(8, 8) == [8]


def test_c18_r1():
    # [R1/fronteira] Logo abaixo do limite do último dígito par: intervalo 9 a 9 não tem pares
    assert generate_integers(9, 9) == []


def test_c19_r1():
    # [R1/fronteira] Intervalo 1 a 1 (dígito ímpar no limite inferior) retorna lista vazia
    assert generate_integers(1, 1) == []


def test_c20_r1():
    # [R1/fronteira] Intervalo 8 a 10 contém apenas o par 8 no limite superior
    assert generate_integers(8, 10) == [8]


def test_c21_r1():
    # [R1/fronteira] Intervalo 10 a 8 (invertido, limite superior fora dos dígitos) retorna [8]
    assert generate_integers(10, 8) == [8]


def test_c22_r1():
    # [R1/fronteira] Intervalo 14 a 10 (invertido, fora dos dígitos) retorna lista vazia
    assert generate_integers(14, 10) == []


def test_c23_r1():
    # [R1/fronteira] Intervalo 0 a 0 retorna [0], pois 0 é par
    assert generate_integers(0, 0) == [0]
