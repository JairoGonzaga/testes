"""Testes gerados pela condição B2 (agente v2) para hef097_multiply."""

import math

import pytest

from alvo import multiply


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: unidades 8 e 2 produzem 16
    assert multiply(148, 412) == 16


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: unidades 9 e 8 produzem 72
    assert multiply(19, 28) == 72


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: unidade 0 em um dos operandos zera o produto
    assert multiply(2020, 1851) == 0


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com negativo: unidade de -15 é 5, 4*5=20
    assert multiply(14, -15) == 20


def test_c5_r1():
    # [R1/normal] Ambos os números com um único dígito
    assert multiply(3, 7) == 21


def test_c6_r1():
    # [R1/normal] Ambos os argumentos com unidade 1 produzem 1
    assert multiply(11, 21) == 1


def test_c7_r1():
    # [R1/normal] Unidades 5 e 5 produzem 25
    assert multiply(105, 25) == 25


def test_c8_r1():
    # [R1/normal] Unidades 9 e 9 produzem 81
    assert multiply(99, 19) == 81


def test_c9_r1():
    # [R1/normal] Ambos os argumentos negativos: unidades 3 e 7 produzem 21
    assert multiply(-13, -27) == 21


def test_c10_r1():
    # [R1/normal] Primeiro argumento negativo: unidades 3 e 2 produzem 6
    assert multiply(-123, 42) == 6


def test_c11_r1():
    # [R1/normal] Segundo argumento negativo com unidade 9: -9 tem unidade 9, produto com 2 é 18
    assert multiply(2, -9) == 18


def test_c12_r1():
    # [R1/fronteira] Zero como primeiro argumento (unidade 0) produz 0
    assert multiply(0, 7) == 0


def test_c13_r1():
    # [R1/fronteira] Zero como segundo argumento (unidade 0) produz 0
    assert multiply(7, 0) == 0


def test_c14_r1():
    # [R1/fronteira] Ambos zero produzem 0
    assert multiply(0, 0) == 0


def test_c15_r1():
    # [R1/fronteira] Número de dígito único igual a 1 é elemento neutro da unidade
    assert multiply(1, 9) == 9


def test_c16_r1():
    # [R1/fronteira] Valor grande cuja unidade é 9 combinado com unidade 9 produz 81
    assert multiply(10**9 + 9, 9) == 81


def test_c17_r1():
    # [R1/fronteira] Inteiro grande com unidade 0 produz 0 mesmo com outro grande
    assert multiply(10**20, 10**20 + 3) == 0


def test_c18_r1():
    # [R1/normal] Números grandes: unidades 7 e 3 produzem 21
    assert multiply(123456789017, 98765432103) == 21


def test_c19_r1():
    # [R1/normal] Números grandes negativos: unidades 4 e 6 produzem 24
    assert multiply(-8888888884, -999999996) == 24


def test_c20_r1():
    # [R1/normal] Unidades 2 e 4 produzem 8 com dezenas diferentes
    assert multiply(52, 34) == 8


def test_c21_r1():
    # [R1/normal] Unidades 6 e 6 produzem 36, o produto das unidades sem redução
    assert multiply(16, 6) == 36


def test_c22_r1():
    # [R1/normal] Unidade 1 de um lado com unidade 0 do outro produz 0
    assert multiply(1, 10) == 0
