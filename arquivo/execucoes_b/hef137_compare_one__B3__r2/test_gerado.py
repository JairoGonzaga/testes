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
    # [R1/normal] int vs string com vírgula decimal maior: retorna a string
    r = compare_one(1, '2,3')
    assert type(r).__name__ == 'str'
    assert r == '2,3'


def test_c3_r1():
    # [R1/normal] string com vírgula vs string inteira maior: retorna a segunda string
    r = compare_one('5,1', '6')
    assert type(r).__name__ == 'str'
    assert r == '6'


def test_c4_r1():
    # [R1/normal] string '1' vs int 1 são iguais como números: retorna None
    r = compare_one('1', 1)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c5_r1():
    # [R1/normal] dois inteiros, o segundo maior: retorna o segundo inteiro
    r = compare_one(3, 7)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c6_r1():
    # [R1/normal] dois inteiros, o primeiro maior: retorna o primeiro inteiro
    r = compare_one(9, 4)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c7_r1():
    # [R1/normal] dois floats, o primeiro maior: retorna o primeiro float
    r = compare_one(3.5, 2.25)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(3.5, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] dois floats, o segundo maior: retorna o segundo float
    r = compare_one(1.25, 4.75)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.75, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] float vs int, o int é maior: retorna o int
    r = compare_one(2.5, 3)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c10_r1():
    # [R1/normal] duas strings com ponto decimal, a segunda maior: retorna a segunda string
    r = compare_one('1.5', '2.5')
    assert type(r).__name__ == 'str'
    assert r == '2.5'


def test_c11_r1():
    # [R1/normal] duas strings com vírgula decimal, a primeira maior: retorna a primeira string
    r = compare_one('3,5', '2,5')
    assert type(r).__name__ == 'str'
    assert r == '3,5'


def test_c12_r1():
    # [R1/normal] string com ponto vs float igual ao valor: iguais, retorna None
    r = compare_one('2.5', 2.5)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c13_r1():
    # [R1/normal] string com vírgula vs float igual ao valor: iguais, retorna None
    r = compare_one('2,5', 2.5)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c14_r1():
    # [R1/normal] dois inteiros iguais: retorna None
    r = compare_one(4, 4)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c15_r1():
    # [R1/normal] duas strings iguais numericamente com separadores diferentes: retorna None
    r = compare_one('1,5', '1.5')
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c16_r1():
    # [R1/fronteira] valores negativos: o menos negativo é o maior
    r = compare_one(-3, -1)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c17_r1():
    # [R1/fronteira] zero contra número negativo: zero é maior
    r = compare_one(0, -0.5)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/fronteira] diferença mínima entre floats: retorna o maior
    r = compare_one(1.0, 1.0001)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.0001, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/fronteira] zero contra zero em float e int: iguais, retorna None
    r = compare_one(0, 0.0)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c20_r1():
    # [R1/fronteira] string com vírgula vs string com ponto de mesmo valor: iguais, retorna None
    r = compare_one('0,75', '0.75')
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c21_r1():
    # [R1/fronteira] string numérica negativa com vírgula vs int menos negativo: retorna o int
    r = compare_one('-2,5', -1)
    assert type(r).__name__ == 'int'
    assert r == -1
