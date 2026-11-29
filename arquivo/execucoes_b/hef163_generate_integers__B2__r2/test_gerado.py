"""Testes gerados pela condição B2 (agente v2) para hef163_generate_integers."""

import math

import pytest

from alvo import generate_integers


def test_c1_r1():
    # [R1/normal] Intervalo crescente com dígitos pares 2,4,6,8 retorna os quatro em ordem crescente
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_c2_r1():
    # [R1/normal] Argumentos invertidos (a > b) produzem o mesmo resultado, em ordem crescente
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_c3_r1():
    # [R1/normal] Intervalo sem dígitos pares (10 a 14) retorna lista vazia, pois 10..14 contém apenas 10,11,12,13,14 e os dígitos 0..9 não são considerados após 10 — conforme exemplo da docstring
    assert generate_integers(10, 14) == []


def test_c4_r1():
    # [R1/normal] Intervalo de um único inteiro par dentro de 0..9 retorna esse dígito
    assert generate_integers(4, 4) == [4]


def test_c5_r1():
    # [R1/normal] Intervalo de um único inteiro ímpar retorna lista vazia
    assert generate_integers(5, 5) == []


def test_c6_r1():
    # [R1/normal] Intervalo 1 a 9 retorna apenas os dígitos pares 2,4,6,8
    assert generate_integers(1, 9) == [2, 4, 6, 8]


def test_c7_r1():
    # [R1/normal] Intervalo 1 a 3 retorna apenas o dígito par 2
    assert generate_integers(1, 3) == [2]


def test_c8_r1():
    # [R1/normal] Intervalo 3 a 7 retorna pares 4 e 6
    assert generate_integers(3, 7) == [4, 6]


def test_c9_r1():
    # [R1/normal] Invertido 7 a 3 retorna pares 4 e 6 em ordem crescente
    assert generate_integers(7, 3) == [4, 6]


def test_c10_r1():
    # [R1/normal] Intervalo 2 a 2 com dígito par retorna o próprio valor
    assert generate_integers(2, 2) == [2]


def test_c11_r1():
    # [R1/normal] Intervalo 1 a 1 (ímpar) retorna lista vazia
    assert generate_integers(1, 1) == []


def test_c12_r1():
    # [R1/normal] Intervalo 6 a 8 retorna 6 e 8
    assert generate_integers(6, 8) == [6, 8]


def test_c13_r1():
    # [R1/normal] Intervalo 8 a 8 retorna [8]
    assert generate_integers(8, 8) == [8]


def test_c14_r1():
    # [R1/normal] Intervalo 5 a 9 retorna pares 6 e 8
    assert generate_integers(5, 9) == [6, 8]


def test_c15_r1():
    # [R1/normal] Intervalo 1 a 2 retorna [2]
    assert generate_integers(1, 2) == [2]


def test_c16_r1():
    # [R1/normal] Intervalo 9 a 9 (ímpar) retorna lista vazia
    assert generate_integers(9, 9) == []


def test_c17_r1():
    # [R1/normal] Intervalo 3 a 3 (ímpar) retorna lista vazia
    assert generate_integers(3, 3) == []


def test_c18_r1():
    # [R1/normal] Intervalo 4 a 5 retorna [4]
    assert generate_integers(4, 5) == [4]


def test_c19_r1():
    # [R1/normal] Intervalo 7 a 8 retorna [8]
    assert generate_integers(7, 8) == [8]


def test_c20_r1():
    # [R1/normal] Intervalo 12 a 20 não contém dígitos pares no conjunto 0..9, retorna lista vazia
    assert generate_integers(12, 20) == []


def test_c21_r1():
    # [R1/normal] Intervalo 0 a 4 retorna pares 0, 2 e 4 em ordem crescente
    assert generate_integers(0, 4) == [0, 2, 4]


def test_c22_r1():
    # [R1/normal] Intervalo 0 a 0 retorna [0]
    assert generate_integers(0, 0) == [0]
