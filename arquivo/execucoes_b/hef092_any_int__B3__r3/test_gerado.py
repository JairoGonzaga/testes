"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef092_any_int."""

import math

import pytest

from alvo import any_int


def test_c1_r1():
    # [R1/normal] x é a soma de y e z (inteiros positivos) -> True
    r = any_int(5, 2, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] y é a soma de x e z -> True
    r = any_int(2, 5, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] z é a soma de x e y -> True (exemplo any_int(5,2,7))
    r = any_int(5, 2, 7)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] nenhum número é soma dos outros dois -> False (exemplo any_int(3,2,2))
    r = any_int(3, 2, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] um número negativo com soma válida -> True (exemplo any_int(3,-2,1))
    r = any_int(3, -2, 1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] todos zero: 0 == 0+0 -> True
    r = any_int(0, 0, 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] inteiros, nenhuma soma coincide -> False
    r = any_int(1, 2, 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] todos negativos, nenhuma soma coincide -> False
    r = any_int(-1, -2, -3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] soma válida com negativos: 1 == 4 + (-3) -> True
    r = any_int(4, -3, 1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/fronteira] número quase igual à soma (diferença de 1) -> False
    r = any_int(5, 2, 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/fronteira] soma igual ao segundo argumento com zero -> True
    r = any_int(7, 0, 7)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/fronteira] um zero e dois iguais: 3 == 0+3 -> True
    r = any_int(0, 3, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] todos iguais e não nulos -> False
    r = any_int(2, 2, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] inteiros grandes com soma válida -> True
    r = any_int(1000, 999, 1999)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] inteiros grandes sem soma válida -> False
    r = any_int(1000, 999, 1998)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/invalida] primeiro argumento float (3.0) com valores inteiros -> False
    r = any_int(3.0, 1, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/invalida] segundo argumento não inteiro (2.5) -> False
    r = any_int(3, 2.5, 0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/invalida] float fracionário que completaria a soma -> False (exemplo any_int(3.6,-2.2,2))
    r = any_int(3.6, -2.2, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/invalida] argumento string em vez de número -> False
    r = any_int('1', 2, 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/invalida] argumento booleano considerado não inteiro -> False
    r = any_int(True, 0, 1)
    assert type(r).__name__ == 'bool'
    assert r == False
