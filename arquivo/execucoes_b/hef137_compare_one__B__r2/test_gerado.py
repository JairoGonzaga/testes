"""Testes gerados pela condição B (agente) para hef137_compare_one."""

import math

import pytest

from alvo import compare_one


def test_c1_r1():
    # [R1/normal] Inteiro vs float: retorna o maior (float 2.5)
    assert compare_one(1, 2.5) == pytest.approx(2.5)


def test_c2_r1():
    # [R1/normal] Inteiro vs string com vírgula decimal: retorna a string maior, preservando o tipo
    assert compare_one(1, '2,3') == '2,3'


def test_c3_r1():
    # [R1/normal] Duas strings com vírgula decimal: retorna a string de maior valor real
    assert compare_one('5,1', '6') == '6'


def test_c4_r1():
    # [R1/normal] String representando número igual ao inteiro: valores são iguais, retorna None
    assert compare_one('1', 1) == None


def test_c5_r1():
    # [R1/normal] Inteiros distintos: retorna o maior inteiro, preservando o tipo
    assert compare_one(3, 7) == 7


def test_c6_r1():
    # [R1/normal] Inteiros distintos com o maior na primeira posição
    assert compare_one(7, 3) == 7


def test_c7_r1():
    # [R1/normal] Floats distintos: retorna o maior float
    assert compare_one(0.5, 0.75) == pytest.approx(0.75)


def test_c8_r1():
    # [R1/normal] Strings com ponto decimal: retorna a string de maior valor real
    assert compare_one('1.5', '1.25') == '1.5'


def test_c9_r1():
    # [R1/normal] Float e string com ponto decimal iguais em valor: retorna None
    assert compare_one(2.5, '2.5') == None


def test_c10_r1():
    # [R1/normal] String com vírgula e float de mesmo valor real: retorna None
    assert compare_one('2,5', 2.5) == None


def test_c11_r1():
    # [R1/normal] Strings iguais com separadores diferentes (ponto e vírgula): retorna None
    assert compare_one('3.5', '3,5') == None


def test_c12_r1():
    # [R1/fronteira] Valores negativos: o de maior valor real (menos negativo) é retornado
    assert compare_one(-3, -2) == -2


def test_c13_r1():
    # [R1/fronteira] Negativo vs positivo: retorna o positivo
    assert compare_one('-1,5', 0) == 0


def test_c14_r1():
    # [R1/fronteira] Zero como valor de comparação com string negativa com vírgula
    assert compare_one('-0,5', '0') == '0'


def test_c15_r1():
    # [R1/fronteira] Dois zeros em formas diferentes (inteiro e string): são iguais, retorna None
    assert compare_one(0, '0,0') == None


def test_c16_r1():
    # [R1/fronteira] Diferença mínima entre dois floats representáveis via string com vírgula
    assert compare_one('0,001', '0,0011') == '0,0011'


def test_c17_r1():
    # [R1/fronteira] Inteiros grandes: comparação correta sem perda de precisão
    assert compare_one(10**30, 10**30 + 1) == 10**30 + 1


def test_c18_r1():
    # [R1/fronteira] Inteiros grandes iguais: retorna None
    assert compare_one(10**30, 10**30) == None


def test_c19_r1():
    # [R1/fronteira] String com vírgula de valor muito pequeno vs zero
    assert compare_one('0,0001', 0) == '0,0001'


def test_c20_r1():
    # [R1/fronteira] String com um único dígito igual ao inteiro: retorna None
    assert compare_one('7', 7) == None
