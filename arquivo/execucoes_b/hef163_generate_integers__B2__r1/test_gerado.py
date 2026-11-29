"""Testes gerados pela condição B2 (agente v2) para hef163_generate_integers."""

import math

import pytest

from alvo import generate_integers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: intervalo crescente 2..8 retorna pares em ordem crescente
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: argumentos invertidos (a > b) produzem o mesmo resultado
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: intervalo 10..14 sem dígitos pares no intervalo de dígitos 0-9 resulta em lista vazia
    assert generate_integers(10, 14) == []


def test_c4_r1():
    # [R1/normal] Intervalo com a == b par retorna o próprio dígito par
    assert generate_integers(4, 4) == [4]


def test_c5_r1():
    # [R1/normal] Intervalo com a == b ímpar retorna lista vazia
    assert generate_integers(5, 5) == []


def test_c6_r1():
    # [R1/normal] Intervalo 1..10 inclui apenas dígitos pares 2, 4, 6, 8 (10 não é dígito)
    assert generate_integers(1, 10) == [2, 4, 6, 8]


def test_c7_r1():
    # [R1/normal] Inversão de 10 para 1 produz o mesmo resultado que 1 para 10
    assert generate_integers(10, 1) == [2, 4, 6, 8]


def test_c8_r1():
    # [R1/normal] Intervalo 1..3 contém apenas o dígito par 2
    assert generate_integers(1, 3) == [2]


def test_c9_r1():
    # [R1/normal] Intervalo 3..7 contém pares 4 e 6
    assert generate_integers(3, 7) == [4, 6]


def test_c10_r1():
    # [R1/normal] Intervalo 7..3 (invertido) retorna pares 4 e 6 em ordem crescente
    assert generate_integers(7, 3) == [4, 6]


def test_c11_r1():
    # [R1/normal] Intervalo 1..9 inclui todos os dígitos pares de um dígito
    assert generate_integers(1, 9) == [2, 4, 6, 8]


def test_c12_r1():
    # [R1/normal] Intervalo 0..9 inclui o dígito 0 (par) e os demais pares
    assert generate_integers(0, 9) == [0, 2, 4, 6, 8]


def test_c13_r1():
    # [R1/normal] Intervalo 0..0 retorna o dígito 0, que é par
    assert generate_integers(0, 0) == [0]


def test_c14_r1():
    # [R1/normal] Intervalo 9..9 (ímpar) retorna lista vazia
    assert generate_integers(9, 9) == []


def test_c15_r1():
    # [R1/normal] Intervalo 2..2 retorna o próprio dígito par 2
    assert generate_integers(2, 2) == [2]


def test_c16_r1():
    # [R1/normal] Intervalo 15..20 contém apenas dígitos maiores que 9, portanto nenhum dígito par de um algarismo
    assert generate_integers(15, 20) == []


def test_c17_r1():
    # [R1/normal] Intervalo 1..20 contém apenas os dígitos pares de um algarismo 2, 4, 6, 8
    assert generate_integers(1, 20) == [2, 4, 6, 8]


def test_c18_r1():
    # [R1/fronteira] Limite inferior: a = 2 inclui o próprio 2 como primeiro elemento
    assert generate_integers(2, 3) == [2]


def test_c19_r1():
    # [R1/fronteira] Limite superior: b = 8 inclui 8 como último elemento
    assert generate_integers(7, 8) == [8]


def test_c20_r1():
    # [R1/fronteira] Logo abaixo do limite inferior de dígitos pares: intervalo 1..1 não contém pares
    assert generate_integers(1, 1) == []


def test_c21_r1():
    # [R1/fronteira] Logo acima do limite superior de dígitos pares: intervalo 9..9 não contém pares
    assert generate_integers(9, 9) == []


def test_c22_r1():
    # [R1/fronteira] Intervalo 8..10 contém somente o dígito par 8
    assert generate_integers(8, 10) == [8]


def test_c23_r1():
    # [R1/fronteira] Intervalo 9..10 não contém dígito par de um algarismo
    assert generate_integers(9, 10) == []


def test_c24_r1():
    # [R1/fronteira] Intervalo 0..1 contém apenas o dígito par 0
    assert generate_integers(0, 1) == [0]
