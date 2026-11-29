"""Testes gerados pela condição B2 (agente v2) para hef137_compare_one."""

import math

import pytest

from alvo import compare_one


def test_c1_r1():
    # [R1/normal] Inteiro vs float: retorna o maior no tipo original (float)
    assert compare_one(1, 2.5) == pytest.approx(2.5)


def test_c2_r1():
    # [R1/normal] Inteiro vs string com vírgula decimal: retorna a string maior
    assert compare_one(1, '2,3') == '2,3'


def test_c3_r1():
    # [R1/normal] Duas strings com vírgula decimal, primeiro é o maior: retorna a string
    assert compare_one('5,1', '6') == '6'


def test_c4_r1():
    # [R1/normal] String representando inteiro vs int de mesmo valor: são iguais, retorna None
    assert compare_one('1', 1) == None


def test_c5_r1():
    # [R1/normal] Dois inteiros, primeiro maior: retorna o primeiro (inteiro)
    assert compare_one(5, 3) == 5


def test_c6_r1():
    # [R1/normal] Dois inteiros, segundo maior: retorna o segundo
    assert compare_one(3, 5) == 5


def test_c7_r1():
    # [R1/normal] Dois floats, segundo maior: retorna o segundo float
    assert compare_one(1.5, 2.75) == pytest.approx(2.75)


def test_c8_r1():
    # [R1/normal] Dois floats, primeiro maior: retorna o primeiro float
    assert compare_one(7.25, 2.5) == pytest.approx(7.25)


def test_c9_r1():
    # [R1/normal] Float vs inteiro, float maior: retorna o float
    assert compare_one(3.5, 2) == pytest.approx(3.5)


def test_c10_r1():
    # [R1/normal] Float vs inteiro, inteiro maior: retorna o inteiro
    assert compare_one(1.5, 4) == 4


def test_c11_r1():
    # [R1/normal] Inteiro vs string com ponto decimal: retorna a string maior no tipo original
    assert compare_one(2, '3.5') == '3.5'


def test_c12_r1():
    # [R1/normal] String com ponto vs inteiro menor: retorna a string
    assert compare_one('10.5', 9) == '10.5'


def test_c13_r1():
    # [R1/normal] Duas strings com vírgula, segunda maior: retorna a segunda string
    assert compare_one('1,5', '2,25') == '2,25'


def test_c14_r1():
    # [R1/normal] String com vírgula vs float de mesmo valor: são iguais, retorna None
    assert compare_one('2,5', 2.5) == None


def test_c15_r1():
    # [R1/normal] Strings iguais com vírgula e ponto (mesmo número): retorna None
    assert compare_one('3,5', '3.5') == None


def test_c16_r1():
    # [R1/fronteira] Dois inteiros iguais: retorna None (limite de igualdade)
    assert compare_one(4, 4) == None


def test_c17_r1():
    # [R1/fronteira] Inteiro 1 vs float 1.0: são iguais, retorna None
    assert compare_one(1, 1.0) == None


def test_c18_r1():
    # [R1/fronteira] Diferença mínima entre floats: retorna o maior
    assert compare_one(1.0, 1.0000001) == pytest.approx(1.0000001)


def test_c19_r1():
    # [R1/fronteira] Zero vs número negativo: retorna zero (inteiro)
    assert compare_one(0, -1) == 0


def test_c20_r1():
    # [R1/fronteira] Dois zeros, um como float e outro como string: são iguais, retorna None
    assert compare_one(0.0, '0') == None


def test_c21_r1():
    # [R1/fronteira] Números negativos: retorna o menos negativo (maior)
    assert compare_one(-5, -2) == -2


def test_c22_r1():
    # [R1/fronteira] Negativo como string com vírgula vs positivo: retorna o positivo
    assert compare_one('-0,5', 0.1) == pytest.approx(0.1)


def test_c23_r1():
    # [R1/fronteira] Inteiros grandes: retorna o maior sem perda de precisão
    assert compare_one(10**30, 10**30 + 1) == 10**30 + 1


def test_c24_r1():
    # [R1/invalida] Entrada de tipo não suportado (lista) deve gerar exceção
    with pytest.raises(TypeError):
        compare_one([1], 2)


def test_c25_r1():
    # [R1/invalida] Entrada None não é número nem string: deve gerar exceção
    with pytest.raises(TypeError):
        compare_one(None, 2)
