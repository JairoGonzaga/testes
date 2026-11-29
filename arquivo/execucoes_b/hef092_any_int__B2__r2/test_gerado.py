"""Testes gerados pela condição B2 (agente v2) para hef092_any_int."""

import math

import pytest

from alvo import any_int


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 5 == 2 + 7 com inteiros, retorna True
    assert any_int(5, 2, 7) == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 3 == 2 + 2 é falso e nenhum número é soma dos outros dois, retorna False
    assert any_int(3, 2, 2) == False


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com negativo: 3 == -2 + 1 + ... (1 == 3 + (-2)), retorna True
    assert any_int(3, -2, 1) == True


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com floats não inteiros, retorna False
    assert any_int(3.6, -2.2, 2) == False


def test_c5_r1():
    # [R1/normal] Primeiro argumento é a soma dos outros dois (2 + 3 = 5), retorna True
    assert any_int(2, 3, 5) == True


def test_c6_r1():
    # [R1/normal] Segundo argumento é a soma dos outros dois (3 = 2 + 1 com ordem trocada), retorna True
    assert any_int(2, 5, 3) == True


def test_c7_r1():
    # [R1/normal] Nenhum número é soma dos outros dois (1, 2, 4), retorna False
    assert any_int(1, 2, 4) == False


def test_c8_r1():
    # [R1/normal] Todos zeros: 0 == 0 + 0, retorna True
    assert any_int(0, 0, 0) == True


def test_c9_r1():
    # [R1/normal] Dois negativos e um positivo: -4 == -1 + (-3)? não; -1 == -4 + 3, retorna True
    assert any_int(-4, -1, 3) == True


def test_c10_r1():
    # [R1/normal] Todos negativos sem relação de soma (-1, -2, -4), retorna False
    assert any_int(-1, -2, -4) == False


def test_c11_r1():
    # [R1/normal] Soma com negativo: -3 == 5 + (-8)? não; 5 == -3 + 8 com 8 presente, retorna True
    assert any_int(-3, 8, 5) == True


def test_c12_r1():
    # [R1/normal] Inteiros grandes que satisfazem a relação, retorna True
    assert any_int(1000000, 999999, 1) == True


def test_c13_r1():
    # [R1/normal] Inteiros grandes que não satisfazem a relação, retorna False
    assert any_int(1000000, 999999, 2) == False


def test_c14_r1():
    # [R1/fronteira] Limite: soma exatamente igual ao terceiro (1 + 1 = 2), retorna True
    assert any_int(1, 1, 2) == True


def test_c15_r1():
    # [R1/fronteira] Limite logo acima da soma (1 + 1 != 3), retorna False
    assert any_int(1, 1, 3) == False


def test_c16_r1():
    # [R1/fronteira] Limite logo abaixo da soma (1 + 1 != 1), retorna True porque 1 == 1 + 0? Não: 1 != 1 + 1, logo False
    assert any_int(1, 1, 1) == False


def test_c17_r1():
    # [R1/fronteira] Limite com zero: 0 == 5 + (-5), retorna True
    assert any_int(0, 5, -5) == True


def test_c18_r1():
    # [R1/normal] Os três são o mesmo inteiro positivo (5, 5, 5), nenhum é soma dos outros, retorna False
    assert any_int(5, 5, 5) == False


def test_c19_r1():
    # [R1/invalida] Um float inteiro em forma float (5.0) não é inteiro, retorna False
    assert any_int(5.0, 2, 3) == False


def test_c20_r1():
    # [R1/invalida] Um argumento é float não inteiro que satisfaria a soma, retorna False
    assert any_int(2, 3, 5.5) == False


def test_c21_r1():
    # [R1/invalida] Uma string no lugar de número, retorna False
    assert any_int('5', 2, 3) == False


def test_c22_r1():
    # [R1/invalida] Valor booleano não é inteiro considerado válido, retorna False
    assert any_int(True, 0, 1) == False


def test_c23_r1():
    # [R1/invalida] Infinito não é inteiro, retorna False
    assert any_int(float('inf'), 1, 2) == False


def test_c24_r1():
    # [R1/invalida] NaN não é inteiro, retorna False
    assert any_int(float('nan'), 1, 2) == False


def test_c25_r1():
    # [R1/invalida] Valor None não é inteiro, retorna False
    assert any_int(None, 1, 2) == False
