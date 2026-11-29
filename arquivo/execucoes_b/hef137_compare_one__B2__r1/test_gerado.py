"""Testes gerados pela condição B2 (agente v2) para hef137_compare_one."""

import math

import pytest

from alvo import compare_one


def test_c1_r1():
    # [R1/normal] Inteiro menor contra float maior: retorna o float maior no tipo original
    assert compare_one(1, 2.5) == pytest.approx(2.5)


def test_c2_r1():
    # [R1/normal] Inteiro maior contra float menor: retorna o inteiro maior no tipo original
    assert compare_one(3, 2.5) == 3


def test_c3_r1():
    # [R1/normal] Int contra string com vírgula decimal maior: retorna a string original
    assert compare_one(1, '2,3') == '2,3'


def test_c4_r1():
    # [R1/normal] String com vírgula contra string sem separador: retorna a string maior no tipo original
    assert compare_one('5,1', '6') == '6'


def test_c5_r1():
    # [R1/normal] String com vírgula maior contra string inteira menor
    assert compare_one('6,5', '6') == '6,5'


def test_c6_r1():
    # [R1/normal] String com ponto decimal como representação real: retorna a string maior
    assert compare_one('2.7', '2.5') == '2.7'


def test_c7_r1():
    # [R1/normal] String com ponto decimal contra string com vírgula: compara valores reais e retorna a maior string
    assert compare_one('1.5', '1,6') == '1,6'


def test_c8_r1():
    # [R1/normal] Dois inteiros diferentes: retorna o maior
    assert compare_one(10, 4) == 10


def test_c9_r1():
    # [R1/normal] Dois floats diferentes: retorna o maior
    assert compare_one(0.25, 0.5) == pytest.approx(0.5)


def test_c10_r1():
    # [R1/normal] Dois inteiros negativos: retorna o maior (menos negativo)
    assert compare_one(-7, -3) == -3


def test_c11_r1():
    # [R1/normal] Float negativo contra inteiro positivo: retorna o positivo
    assert compare_one(-1.5, 0) == 0


def test_c12_r1():
    # [R1/normal] Duas strings com ponto decimal diferentes: retorna a string maior
    assert compare_one('0.9', '0.10') == '0.9'


def test_c13_r1():
    # [R1/normal] Float contra string com vírgula maior: retorna a string
    assert compare_one(4.2, '4,3') == '4,3'


def test_c14_r1():
    # [R1/normal] String com vírgula contra int menor: retorna a string com vírgula
    assert compare_one('12,5', 12) == '12,5'


def test_c15_r1():
    # [R1/normal] Inteiro maior contra string menor com vírgula: retorna o inteiro
    assert compare_one(20, '19,9') == 20


def test_c16_r1():
    # [R1/fronteira] Zero contra valor negativo muito pequeno: retorna zero
    assert compare_one(0, -0.0001) == 0


def test_c17_r1():
    # [R1/fronteira] Valores quase iguais (diferença mínima) como floats: retorna o maior
    assert compare_one(1.0000001, 1.0) == pytest.approx(1.0000001)


def test_c18_r1():
    # [R1/fronteira] Valores iguais como inteiros: retorna None
    assert compare_one(5, 5) == None


def test_c19_r1():
    # [R1/fronteira] Valores iguais como floats: retorna None
    assert compare_one(2.5, 2.5) == None


def test_c20_r1():
    # [R1/fronteira] Igualdade entre float e string com vírgula equivalente: retorna None
    assert compare_one(2.5, '2,5') == None


def test_c21_r1():
    # [R1/fronteira] Igualdade entre inteiro e string equivalente: retorna None
    assert compare_one(1, '1') == None


def test_c22_r1():
    # [R1/fronteira] Igualdade entre strings com vírgula e ponto equivalentes: retorna None
    assert compare_one('3,5', '3.5') == None


def test_c23_r1():
    # [R1/fronteira] Igualdade entre strings idênticas: retorna None
    assert compare_one('7,25', '7,25') == None


def test_c24_r1():
    # [R1/normal] Inteiro grande contra float menor: retorna o inteiro grande
    assert compare_one(10**30, 1.5) == 10**30
