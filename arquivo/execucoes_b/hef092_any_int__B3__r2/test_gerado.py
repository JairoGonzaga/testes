"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef092_any_int."""

import math

import pytest

from alvo import any_int


def test_c1_r1():
    # [R1/normal] z é soma de x e y (exemplo 5,2,7 -> True)
    r = any_int(5, 2, 7)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] nenhum número é soma dos outros dois (3,2,2 -> False)
    r = any_int(3, 2, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] com números negativos, x é soma de y e z (3,-2,1 -> True)
    r = any_int(3, -2, 1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] y é soma de x e z com inteiros positivos
    r = any_int(2, 5, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] x é soma de y e z, inteiros positivos
    r = any_int(7, 3, 4)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] nenhuma relação de soma entre inteiros positivos
    r = any_int(1, 2, 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] todos zeros: 0 = 0 + 0 é verdadeiro
    r = any_int(0, 0, 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] y é soma de x e z com negativos (-2 = -5 + 3)
    r = any_int(-5, -2, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] inteiros negativos sem relação de soma
    r = any_int(-1, -2, -4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] zero como parcela: 4 = 4 + 0
    r = any_int(4, 0, 4)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] zero na primeira posição: 3 = 0 + 3
    r = any_int(0, 3, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/fronteira] 1 = 1 + 0 com zero na posição do meio
    r = any_int(1, 0, 1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] pares opostos sem relação de soma: 0 não é soma de 5 e -5 como alvo fora dos pares
    r = any_int(5, -5, 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/fronteira] valores grandes porém inteiros: 1000 = 999 + 1
    r = any_int(999, 1, 1000)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] quase soma: 5 != 2 + 2 (desvio de uma unidade)
    r = any_int(5, 2, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/invalida] primeiro argumento não inteiro (float 3.6) deve retornar False
    r = any_int(3.6, -2.2, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/invalida] float com parte inteira mesmo valor (2.0) não é inteiro pela regra -> False
    r = any_int(2.0, 1, 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/invalida] string numérica em vez de inteiro -> False
    r = any_int('2', 1, 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/invalida] terceiro argumento None -> False
    r = any_int(1, 2, None)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/invalida] bool é subclasse de int; entrada invalida mista de tipo
    r = any_int(True, 1, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/invalida] lista como argumento -> False
    r = any_int([1], 2, 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/invalida] float não finito (inf) -> False
    r = any_int(float('inf'), 1, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c23_r1():
    # [R1/invalida] segundo argumento float não inteiro 0.5 com soma aparentemente valida -> False
    r = any_int(1, 0.5, 1.5)
    assert type(r).__name__ == 'bool'
    assert r == False
