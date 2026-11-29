"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef137_compare_one."""

import math

import pytest

from alvo import compare_one


def test_c1_r1():
    # [R1/normal] inteiro menor vs float maior: retorna o float maior
    r = compare_one(1, 2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.5, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] inteiro vs string com vírgula decimal: retorna a string maior
    r = compare_one(1, '2,3')
    assert type(r).__name__ == 'str'
    assert r == '2,3'


def test_c3_r1():
    # [R1/normal] duas strings numéricas com vírgula: retorna a string com maior valor real
    r = compare_one('5,1', '6')
    assert type(r).__name__ == 'str'
    assert r == '6'


def test_c4_r1():
    # [R1/normal] string com vírgula vs inteiro, string é maior: retorna a string
    r = compare_one('3,5', 3)
    assert type(r).__name__ == 'str'
    assert r == '3,5'


def test_c5_r1():
    # [R1/normal] inteiros distintos: retorna o maior inteiro
    r = compare_one(7, 4)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c6_r1():
    # [R1/normal] floats distintos: retorna o maior float
    r = compare_one(0.5, 0.75)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.75, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] strings com ponto decimal: compara como números reais e retorna a string maior
    r = compare_one('2.5', '2.25')
    assert type(r).__name__ == 'str'
    assert r == '2.5'


def test_c8_r1():
    # [R1/normal] ordem invertida: maior valor no segundo argumento, retorna o segundo
    r = compare_one(3, 8)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c9_r1():
    # [R1/normal] valores negativos: retorna o menos negativo
    r = compare_one(-5, -2)
    assert type(r).__name__ == 'int'
    assert r == -2


def test_c10_r1():
    # [R1/normal] negativo em string vs positivo em float: retorna o positivo
    r = compare_one('-1,5', 0.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] zero contra negativo: retorna zero
    r = compare_one(0, -1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] inteiros iguais: retorna None
    r = compare_one(5, 5)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c13_r1():
    # [R1/fronteira] inteiro e float de mesmo valor: são iguais, retorna None
    r = compare_one(1, 1.0)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c14_r1():
    # [R1/fronteira] string com vírgula e string com ponto de mesmo valor: são iguais, retorna None
    r = compare_one('2,5', '2.5')
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c15_r1():
    # [R1/fronteira] string e inteiro de mesmo valor numérico: retorna None
    r = compare_one('1', 1)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c16_r1():
    # [R1/fronteira] zero e zero: retorna None
    r = compare_one(0, 0)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c17_r1():
    # [R1/fronteira] diferença mínima entre floats: retorna o maior
    r = compare_one(0.1, 0.2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.2, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/fronteira] strings de mesmo valor com separadores diferentes e zeros à esquerda: retorna None
    r = compare_one('0,5', '0.50')
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c19_r1():
    # [R1/fronteira] string com vírgula, valor um centésimo acima do inteiro: retorna a string
    r = compare_one('1,01', 1)
    assert type(r).__name__ == 'str'
    assert r == '1,01'
