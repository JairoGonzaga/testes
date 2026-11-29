"""Testes gerados pela condição B (agente) para hef092_any_int."""

import math

import pytest

from alvo import any_int


def test_c1_r1():
    # [R1/normal] Um dos números é igual à soma dos outros dois (z = x + y), todos inteiros; retorna True
    assert any_int(5, 2, 7) == True


def test_c2_r1():
    # [R1/normal] Nenhum número é igual à soma dos outros dois, todos inteiros; retorna False
    assert any_int(3, 2, 2) == False


def test_c3_r1():
    # [R1/normal] Um número negativo que é soma dos outros dois (3 = 2 + 1 com um negativo como entrada); retorna True
    assert any_int(3, -2, 1) == True


def test_c4_r1():
    # [R1/normal] Um dos números é float não inteiro, mesmo que a soma coincida; retorna False
    assert any_int(3.6, -2.2, 2) == False


def test_c5_r1():
    # [R1/fronteira] Soma igual à do primeiro argumento (x = y + z) com zero envolvido; retorna True
    assert any_int(0, 0, 0) == True


def test_c6_r1():
    # [R1/fronteira] x é a soma de y e z (posição do argumento x como resultado); retorna True
    assert any_int(7, 2, 5) == True


def test_c7_r1():
    # [R1/fronteira] y é a soma de x e z (posição do argumento y como resultado); retorna True
    assert any_int(2, 7, 5) == True


def test_c8_r1():
    # [R1/fronteira] Soma quase válida, diferença de 1 unidade; retorna False
    assert any_int(5, 2, 6) == False


def test_c9_r1():
    # [R1/normal] Todos os números negativos, nenhum é soma dos outros dois; retorna False
    assert any_int(-1, -2, -3) == False


def test_c10_r1():
    # [R1/fronteira] Inteiros grandes com um deles igual à soma dos outros; retorna True
    assert any_int(10, 10, 20) == True


def test_c11_r1():
    # [R1/fronteira] Um float com valor inteiro (2.0) não é considerado inteiro pela regra; retorna False
    assert any_int(5.0, 2, 3) == False


def test_c12_r1():
    # [R1/invalida] Entrada não numérica (string) em um dos argumentos; retorna False conforme 'em qualquer outro caso'
    assert any_int(5, '2', 3) == False


def test_c13_r1():
    # [R1/invalida] Infinito não é inteiro; retorna False
    assert any_int(float('inf'), 2, 3) == False
