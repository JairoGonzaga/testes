"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef137_compare_one."""

import math

import pytest

from alvo import compare_one


def test_c1_r1():
    # [R1/normal] int menor vs float maior: retorna o float maior
    r = compare_one(1, 2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.5, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] int vs string com vírgula decimal: retorna a string maior
    r = compare_one(1, '2,3')
    assert type(r).__name__ == 'str'
    assert r == '2,3'


def test_c3_r1():
    # [R1/normal] string com vírgula vs string inteira: retorna a string maior
    r = compare_one('5,1', '6')
    assert type(r).__name__ == 'str'
    assert r == '6'


def test_c4_r1():
    # [R1/normal] string '1' vs int 1 são considerados iguais: retorna None
    r = compare_one('1', 1)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c5_r1():
    # [R1/normal] dois inteiros distintos: retorna o maior inteiro
    r = compare_one(3, 7)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c6_r1():
    # [R1/normal] inteiro maior na primeira posição: retorna o primeiro argumento
    r = compare_one(9, 4)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c7_r1():
    # [R1/normal] dois floats distintos: retorna o float maior
    r = compare_one(1.5, 2.25)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.25, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] float maior na primeira posição: retorna o primeiro argumento
    r = compare_one(3.5, 1.25)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(3.5, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] duas strings com vírgula distintas: retorna a string de maior valor real
    r = compare_one('1,5', '1,25')
    assert type(r).__name__ == 'str'
    assert r == '1,5'


def test_c10_r1():
    # [R1/normal] duas strings com ponto decimal distintas: retorna a string de maior valor real
    r = compare_one('2.5', '2.75')
    assert type(r).__name__ == 'str'
    assert r == '2.75'


def test_c11_r1():
    # [R1/normal] string com ponto vs string com vírgula, mesmo valor: retorna None
    r = compare_one('2.5', '2,5')
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c12_r1():
    # [R1/normal] float vs string representando o mesmo valor: retorna None
    r = compare_one(2.5, '2,5')
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c13_r1():
    # [R1/normal] inteiros iguais: retorna None
    r = compare_one(4, 4)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c14_r1():
    # [R1/normal] floats iguais: retorna None
    r = compare_one(2.5, 2.5)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c15_r1():
    # [R1/normal] strings idênticas: retorna None
    r = compare_one('3,5', '3,5')
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c16_r1():
    # [R1/fronteira] valor negativo vs zero: retorna o maior (zero)
    r = compare_one(-1, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] zero vs zero em float e int: são iguais, retorna None
    r = compare_one(0, 0.0)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c18_r1():
    # [R1/fronteira] negativos: retorna o menos negativo
    r = compare_one(-3, -2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(-2.5, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/fronteira] diferença mínima entre floats: retorna o maior
    r = compare_one(1.0, 1.0001)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0001, rel=1e-06, abs=1e-06)


def test_c20_r1():
    # [R1/fronteira] string '0,5' vs float 0.5: são iguais, retorna None
    r = compare_one('0,5', 0.5)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c21_r1():
    # [R1/fronteira] string com vírgula de magnitude menor que inteiro de um dígito: retorna o inteiro
    r = compare_one('0,9', 1)
    assert type(r).__name__ == 'int'
    assert r == 1
