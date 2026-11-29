"""Testes gerados pela condição B2 (agente v2) para hef092_any_int."""

import math

import pytest

from alvo import any_int


def test_c1_r1():
    # [R1/normal] Um dos números é a soma dos outros dois (z = x + y), todos inteiros positivos
    assert any_int(5, 2, 7) == True


def test_c2_r1():
    # [R1/normal] Um dos números é a soma dos outros dois com negativo (y = x + z), todos inteiros
    assert any_int(3, -2, 1) == True


def test_c3_r1():
    # [R1/normal] Primeiro argumento é soma dos outros dois (x = y + z)
    assert any_int(7, 2, 5) == True


def test_c4_r1():
    # [R1/normal] Nenhum número é soma dos outros dois, todos inteiros
    assert any_int(3, 2, 2) == False


def test_c5_r1():
    # [R1/normal] Inteiros sem relação de soma (1, 2, 4)
    assert any_int(1, 2, 4) == False


def test_c6_r1():
    # [R1/normal] Todos zeros: 0 = 0 + 0 é verdadeiro e são inteiros
    assert any_int(0, 0, 0) == True


def test_c7_r1():
    # [R1/normal] Soma com dois negativos: -4 = -1 + -3
    assert any_int(-4, -1, -3) == True


def test_c8_r1():
    # [R1/normal] Inteiros negativos sem relação de soma
    assert any_int(-1, -2, -4) == False


def test_c9_r1():
    # [R1/normal] Soma com zero: 5 = 5 + 0
    assert any_int(5, 0, 5) == True


def test_c10_r1():
    # [R1/normal] Números grandes inteiros que satisfazem a soma
    assert any_int(1000000, 250000, 750000) == True


def test_c11_r1():
    # [R1/normal] Números grandes inteiros sem relação de soma
    assert any_int(1000000, 250000, 750001) == False


def test_c12_r1():
    # [R1/normal] Os três iguais e não nulos: 2 != 2+2, nenhuma soma válida
    assert any_int(2, 2, 2) == False


def test_c13_r1():
    # [R1/fronteira] Soma válida no limite: quase-soma com diferença de 1 deve ser falsa
    assert any_int(5, 2, 6) == False


def test_c14_r1():
    # [R1/fronteira] Diferença de 1 no lado oposto da soma (z = x + y + 1 é falso)
    assert any_int(4, 2, 7) == False


def test_c15_r1():
    # [R1/fronteira] Soma exata com negativo no limite (1 = 3 + (-2))
    assert any_int(1, 3, -2) == True


def test_c16_r1():
    # [R1/invalida] Um argumento float inteiro-valorado (5.0) não é inteiro pelo tipo; soma válida com float deve ser False
    assert any_int(5.0, 2, 7) == False


def test_c17_r1():
    # [R1/invalida] Float não inteiro (3.6) com -2.2 e 2: exemplo da docstring, deve ser False
    assert any_int(3.6, -2.2, 2) == False


def test_c18_r1():
    # [R1/invalida] Float não inteiro em posição do meio, mesmo que a soma coincida
    assert any_int(1, 0.5, 0.5) == False


def test_c19_r1():
    # [R1/invalida] Um dos números é float (3.0) embora a relação de soma exista
    assert any_int(3.0, 1, 2) == False


def test_c20_r1():
    # [R1/invalida] Entrada string não é inteiro; deve retornar False
    assert any_int('5', 2, 7) == False


def test_c21_r1():
    # [R1/invalida] Booleano True é tratado como não-inteiro neste contexto; deve retornar False
    assert any_int(True, 0, 1) == False


def test_c22_r1():
    # [R1/invalida] Infinito não é inteiro; deve retornar False
    assert any_int(float('inf'), 1, 2) == False


def test_c23_r1():
    # [R1/invalida] NaN não é inteiro; deve retornar False
    assert any_int(float('nan'), 1, 2) == False


def test_c24_r1():
    # [R1/normal] Inteiros muito grandes (além de 2^63) que satisfazem a soma
    assert any_int(10**30, 10**30 - 1, 1) == True
