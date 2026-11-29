"""Testes gerados pela condição B2 (agente v2) para hef092_any_int."""

import math

import pytest

from alvo import any_int


def test_c1_r1():
    # [R1/normal] Um dos números é a soma dos outros dois (z = x + y), inteiros positivos
    assert any_int(5, 2, 7) == True


def test_c2_r1():
    # [R1/normal] Um dos números é a soma dos outros dois, com negativo envolvido (x = y + z)
    assert any_int(3, -2, 1) == True


def test_c3_r1():
    # [R1/normal] Primeiro argumento é a soma dos outros dois (x = y + z)
    assert any_int(7, 2, 5) == True


def test_c4_r1():
    # [R1/normal] Segundo argumento é a soma dos outros dois (y = x + z)
    assert any_int(2, 7, 5) == True


def test_c5_r1():
    # [R1/normal] Nenhum número é a soma dos outros dois, todos inteiros
    assert any_int(3, 2, 2) == False


def test_c6_r1():
    # [R1/normal] Inteiros sem relação de soma (1, 2, 4)
    assert any_int(1, 2, 4) == False


def test_c7_r1():
    # [R1/normal] Todos zero: 0 = 0 + 0, inteiros, deve ser True
    assert any_int(0, 0, 0) == True


def test_c8_r1():
    # [R1/normal] Todos negativos, nenhum é soma dos outros (-1, -2, -3): -3 = -1 + -2 seria True; usar caso sem relação (-1, -2, -4)
    assert any_int(-1, -2, -4) == False


def test_c9_r1():
    # [R1/normal] Dois negativos cuja soma é o terceiro negativo (-1, -2, -3): -3 = -1 + -2
    assert any_int(-1, -2, -3) == True


def test_c10_r1():
    # [R1/normal] Soma com zero envolvido: 5 = 5 + 0
    assert any_int(5, 5, 0) == True


def test_c11_r1():
    # [R1/fronteira] Inteiros grandes que satisfazem a soma (limite de magnitude)
    assert any_int(10**30, 10**30, 2*10**30) == True


def test_c12_r1():
    # [R1/fronteira] Quase soma: diferença de 1 em relação à soma deve ser False
    assert any_int(5, 2, 6) == False


def test_c13_r1():
    # [R1/fronteira] Quase soma no outro lado: 6 não é 5 + 2 + 1 nem soma de 5 e 2
    assert any_int(6, 5, 2) == False


def test_c14_r1():
    # [R1/normal] Inteiros iguais não satisfazendo soma (1, 1, 1)
    assert any_int(1, 1, 1) == False


def test_c15_r1():
    # [R1/normal] Soma verdadeira com inteiros grandes e negativo misto (100, 150, -50): 100 = 150 + -50
    assert any_int(100, 150, -50) == True


def test_c16_r1():
    # [R1/normal] Caso sem soma com negativo misto (10, -4, 3)
    assert any_int(10, -4, 3) == False


def test_c17_r1():
    # [R1/invalida] Primeiro argumento é float não inteiro (3.6), mesmo com soma aparente: deve ser False
    assert any_int(3.6, -2.2, 2) == False


def test_c18_r1():
    # [R1/invalida] Float com valor inteiro (5.0) não é inteiro por tipo; soma satisfeita (5.0 = 2 + 3) deve ser False
    assert any_int(5.0, 2, 3) == False


def test_c19_r1():
    # [R1/invalida] Terceiro argumento float com soma satisfeita (2 + 3 = 5.0) deve ser False
    assert any_int(2, 3, 5.0) == False


def test_c20_r1():
    # [R1/invalida] Segundo argumento float não inteiro, soma satisfeita (1 = 0.5 + 0.5) deve ser False
    assert any_int(1, 0.5, 0.5) == False


def test_c21_r1():
    # [R1/invalida] Todos float com soma satisfeita (1.5 = 0.5 + 1.0) deve ser False
    assert any_int(1.5, 0.5, 1.0) == False


def test_c22_r1():
    # [R1/invalida] Argumento string não é inteiro: deve retornar False
    assert any_int('5', 2, 3) == False


def test_c23_r1():
    # [R1/invalida] Argumento booleano não é considerado inteiro na regra: True como 1, soma 1 = 0 + 1 com 0 inteiro, mas True não é inteiro; deve ser False
    assert any_int(True, 0, 1) == False


def test_c24_r1():
    # [R1/invalida] Infinito é float não inteiro, deve ser False
    assert any_int(float('inf'), 1, 2) == False
