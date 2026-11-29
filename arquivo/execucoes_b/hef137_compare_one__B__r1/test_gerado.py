"""Testes gerados pela condição B (agente) para hef137_compare_one."""

import math

import pytest

from alvo import compare_one


def test_c1_r1():
    # [R1/normal] Inteiro vs float: retorna o maior, preservando o tipo do maior (float 2.5)
    assert compare_one(1, 2.5) == pytest.approx(2.5)


def test_c2_r1():
    # [R1/normal] Inteiro vs string real com vírgula decimal: retorna a string maior, preservando o tipo string
    assert compare_one(1, '2,3') == '2,3'


def test_c3_r1():
    # [R1/normal] Duas strings com vírgula decimal: compara valores reais e retorna a string de maior valor
    assert compare_one('5,1', '6') == '6'


def test_c4_r1():
    # [R1/normal] Valores iguais em tipos diferentes (string '1' e inteiro 1) devem retornar None
    assert compare_one('1', 1) == None


def test_c5_r1():
    # [R1/normal] Inteiros distintos: retorna o maior inteiro
    assert compare_one(3, 7) == 7


def test_c6_r1():
    # [R1/normal] Inteiros distintos com o maior na primeira posição
    assert compare_one(9, 4) == 9


def test_c7_r1():
    # [R1/normal] Floats distintos: retorna o maior float
    assert compare_one(1.5, 0.25) == pytest.approx(1.5)


def test_c8_r1():
    # [R1/normal] Strings com ponto decimal: compara valores reais e retorna a string maior
    assert compare_one('1.5', '0.9') == '1.5'


def test_c9_r1():
    # [R1/normal] Mistura de ponto e vírgula como separador decimal em strings: 1.5 é menor que 2,5
    assert compare_one('1.5', '2,5') == '2,5'


def test_c10_r1():
    # [R1/normal] Duas strings iguais em valor real mas com separadores diferentes ('1,5' e '1.5') devem retornar None
    assert compare_one('1,5', '1.5') == None


def test_c11_r1():
    # [R1/normal] Floats iguais devem retornar None
    assert compare_one(2.5, 2.5) == None


def test_c12_r1():
    # [R1/normal] Inteiros iguais devem retornar None
    assert compare_one(4, 4) == None


def test_c13_r1():
    # [R1/normal] Float igual a inteiro (2.0 e 2) devem retornar None por serem valores iguais
    assert compare_one(2.0, 2) == None


def test_c14_r1():
    # [R1/fronteira] Valores negativos: -1 é maior que -2, retorna -1
    assert compare_one(-2, -1) == -1


def test_c15_r1():
    # [R1/fronteira] Zero contra valor negativo: retorna 0
    assert compare_one(0, -0.5) == 0


def test_c16_r1():
    # [R1/fronteira] Diferença mínima entre floats: retorna o maior
    assert compare_one(1.0, 1.0000001) == pytest.approx(1.0000001)


def test_c17_r1():
    # [R1/fronteira] String com vírgula contra inteiro de mesmo valor real: são iguais, retorna None
    assert compare_one('2,0', 2) == None


def test_c18_r1():
    # [R1/fronteira] String de zero com vírgula contra zero float: são iguais, retorna None
    assert compare_one('0,0', 0.0) == None
