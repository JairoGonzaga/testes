"""Testes gerados pela condição B (agente) para hef092_any_int."""

import math

import pytest

from alvo import any_int


def test_c1_r1():
    # [R1/normal] Um número é igual à soma dos outros dois (z = x + y), todos inteiros: retorna True
    assert any_int(5, 2, 7) == True


def test_c2_r1():
    # [R1/normal] Nenhum número é igual à soma dos outros dois, todos inteiros: retorna False
    assert any_int(3, 2, 2) == False


def test_c3_r1():
    # [R1/normal] Com número negativo, x = y + z (1 = 3 + (-2)) com inteiros: retorna True
    assert any_int(3, -2, 1) == True


def test_c4_r1():
    # [R1/normal] Um dos números não é inteiro (float 3.6 e -2.2), mesmo que a soma coincida, retorna False
    assert any_int(3.6, -2.2, 2) == False


def test_c5_r1():
    # [R1/normal] Primeiro argumento é a soma dos outros dois (x = y + z) com inteiros: retorna True
    assert any_int(4, 1, 3) == True


def test_c6_r1():
    # [R1/normal] Segundo argumento é a soma dos outros dois (y = x + z) com inteiros: retorna True
    assert any_int(1, 4, 3) == True


def test_c7_r1():
    # [R1/fronteira] Todos os números zero (0 = 0 + 0) com inteiros: retorna True
    assert any_int(0, 0, 0) == True


def test_c8_r1():
    # [R1/fronteira] Soma igual a zero com negativos (x = y + z, 0 = 5 + (-5)): retorna True
    assert any_int(0, 5, -5) == True


def test_c9_r1():
    # [R1/fronteira] Quase soma válida, mas diferença de uma unidade (5, 2, 2 não satisfaz nenhuma igualdade): retorna False
    assert any_int(5, 2, 2) == False


def test_c10_r1():
    # [R1/fronteira] Float com valor inteiro (4.0 = 2 + 2) não é inteiro de fato: retorna False
    assert any_int(4.0, 2, 2) == False


def test_c11_r1():
    # [R1/invalida] Todos os números são floats mesmo com a relação de soma válida: retorna False
    assert any_int(1.5, 0.5, 1.0) == False


def test_c12_r1():
    # [R1/invalida] Entrada string não é inteiro: retorna False
    assert any_int('5', 2, 3) == False


def test_c13_r1():
    # [R1/invalida] Entrada booleana não é considerada inteiro para esta regra, mesmo com relação de soma (True = 0 + 1 em Python): retorna False
    assert any_int(True, 0, 1) == False
