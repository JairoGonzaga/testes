"""Testes gerados pela condição B2 (agente v2) para hef137_compare_one."""

import math

import pytest

from alvo import compare_one


def test_c1_r1():
    # [R1/normal] Inteiro vs float: retorna o maior na tipo original (float)
    assert compare_one(1, 2.5) == pytest.approx(2.5)


def test_c2_r1():
    # [R1/normal] Inteiro vs string com vírgula decimal: retorna a string maior
    assert compare_one(1, '2,3') == '2,3'


def test_c3_r1():
    # [R1/normal] String com vírgula vs string: retorna a string de maior valor real
    assert compare_one('5,1', '6') == '6'


def test_c4_r1():
    # [R1/normal] String vs inteiro com mesmo valor real: são iguais, retorna None
    assert compare_one('1', 1) == None


def test_c5_r1():
    # [R1/normal] Dois inteiros, o primeiro maior, retorna o primeiro na sua tipo (int)
    assert compare_one(7, 3) == 7


def test_c6_r1():
    # [R1/normal] Dois inteiros, o segundo maior, retorna o segundo na sua tipo (int)
    assert compare_one(3, 7) == 7


def test_c7_r1():
    # [R1/normal] Dois floats, o primeiro maior
    assert compare_one(4.5, 1.25) == pytest.approx(4.5)


def test_c8_r1():
    # [R1/normal] Dois floats, o segundo maior
    assert compare_one(1.25, 4.5) == pytest.approx(4.5)


def test_c9_r1():
    # [R1/normal] Duas strings com ponto decimal, o primeiro maior: retorna a string original
    assert compare_one('3.7', '2.1') == '3.7'


def test_c10_r1():
    # [R1/normal] Duas strings com vírgula decimal, o segundo maior: retorna a string original
    assert compare_one('1,5', '2,75') == '2,75'


def test_c11_r1():
    # [R1/normal] String com ponto vs string com vírgula representando o mesmo valor: são iguais, retorna None
    assert compare_one('2.5', '2,5') == None


def test_c12_r1():
    # [R1/normal] Float vs string com vírgula, string maior
    assert compare_one(2.5, '3,5') == '3,5'


def test_c13_r1():
    # [R1/normal] Float vs string com ponto, float maior
    assert compare_one(9.9, '0.5') == pytest.approx(9.9)


def test_c14_r1():
    # [R1/normal] Valores negativos: retorna o maior (menos negativo)
    assert compare_one(-3, -1.5) == pytest.approx(-1.5)


def test_c15_r1():
    # [R1/normal] Negativo em string com vírgula vs positivo inteiro
    assert compare_one('-2,5', 1) == 1


def test_c16_r1():
    # [R1/fronteira] Zero vs valor negativo: zero é maior
    assert compare_one(0, -0.1) == 0


def test_c17_r1():
    # [R1/fronteira] Zero como string vs zero como inteiro: iguais, retorna None
    assert compare_one('0,0', 0) == None


def test_c18_r1():
    # [R1/fronteira] Diferença mínima entre floats: retorna o maior
    assert compare_one(1.0000001, 1.0) == pytest.approx(1.0000001)


def test_c19_r1():
    # [R1/fronteira] Dois inteiros iguais: retorna None
    assert compare_one(5, 5) == None


def test_c20_r1():
    # [R1/fronteira] Dois floats iguais: retorna None
    assert compare_one(2.5, 2.5) == None


def test_c21_r1():
    # [R1/fronteira] Strings iguais com separadores diferentes e zeros à direita: iguais, retorna None
    assert compare_one('1,50', '1.5') == None


def test_c22_r1():
    # [R1/fronteira] Inteiro grande vs float, com inteiro maior
    assert compare_one(10**30, 1.5) == 10**30


def test_c23_r1():
    # [R1/invalida] Entrada com tipo não numérico nem string (None) deve ser rejeitada
    with pytest.raises(TypeError):
        compare_one(None, 1)


def test_c24_r1():
    # [R1/invalida] String que não representa número real deve ser rejeitada
    with pytest.raises(ValueError):
        compare_one('abc', 1)
