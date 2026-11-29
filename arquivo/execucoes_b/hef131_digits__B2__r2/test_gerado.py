"""Testes gerados pela condição B2 (agente v2) para hef131_digits."""

import math

import pytest

from alvo import digits


def test_c1_r1():
    # [R1/normal] Um único dígito ímpar retorna ele mesmo (exemplo da docstring)
    assert digits(1) == 1


def test_c2_r1():
    # [R1/normal] Um único dígito par, todos pares, retorna 0 (exemplo da docstring)
    assert digits(4) == 0


def test_c3_r1():
    # [R1/normal] Produto dos dígitos ímpares de 235: 3*5 = 15 (exemplo da docstring)
    assert digits(235) == 15


def test_c4_r1():
    # [R1/normal] Número com todos os dígitos ímpares: 1357 -> 1*3*5*7 = 105
    assert digits(1357) == 105


def test_c5_r1():
    # [R1/normal] Todos dígitos pares, número com vários dígitos: 2468 -> 0
    assert digits(2468) == 0


def test_c6_r1():
    # [R1/normal] Mistura de pares e ímpares: 13579 -> 945
    assert digits(13579) == 945


def test_c7_r1():
    # [R1/normal] Um ímpar seguido de pares: 102 -> apenas 1 é ímpar, resultado 1
    assert digits(102) == 1


def test_c8_r1():
    # [R1/normal] Pares no início e ímpar no final: 248 não tem ímpar -> 0
    assert digits(248) == 0


def test_c9_r1():
    # [R1/normal] Par no meio de ímpares: 315 -> 3*5 = 15 (dígito par ausente do produto)
    assert digits(315) == 15


def test_c10_r1():
    # [R1/normal] Dígitos ímpares repetidos: 333 -> 27
    assert digits(333) == 27


def test_c11_r1():
    # [R1/normal] Zeros são pares e não entram no produto: 1005 -> 1*5 = 5
    assert digits(1005) == 5


def test_c12_r1():
    # [R1/normal] Número só com zeros: 000 equivale a 0 como inteiro, sem dígitos ímpares -> 0
    assert digits(0) == 0


def test_c13_r1():
    # [R1/normal] Dígito 9 é ímpar: 9 -> 9
    assert digits(9) == 9


def test_c14_r1():
    # [R1/normal] Dígito 2 sozinho é par -> 0
    assert digits(2) == 0


def test_c15_r1():
    # [R1/normal] Produto envolvendo 9: 99 -> 81
    assert digits(99) == 81


def test_c16_r1():
    # [R1/normal] Número grande com dígitos ímpares misturados: 1234567 -> 1*3*5*7 = 105
    assert digits(1234567) == 105


def test_c17_r1():
    # [R1/normal] Número grande com um único ímpar entre pares: 2468024 -> 0
    assert digits(2468024) == 0


def test_c18_r1():
    # [R1/normal] Produto com ímpar único em número longo: 20000001 -> 1
    assert digits(20000001) == 1


def test_c19_r1():
    # [R1/fronteira] Menor inteiro positivo com dígito ímpar: 1 (limite inferior de n positivo)
    assert digits(1) == 1


def test_c20_r1():
    # [R1/fronteira] Limite entre par e ímpar: 10 -> 1 (dígito 1 ímpar, 0 par)
    assert digits(10) == 1


def test_c21_r1():
    # [R1/fronteira] Limite 11 -> 1*1 = 1
    assert digits(11) == 1


def test_c22_r1():
    # [R1/fronteira] Limite 12 -> apenas 1 é ímpar -> 1
    assert digits(12) == 1


def test_c23_r1():
    # [R1/fronteira] Valor 3 -> 3, limite do primeiro ímpar maior que 1
    assert digits(3) == 3


def test_c24_r1():
    # [R1/fronteira] Valor 10**30 composto por 1 seguido de zeros: produto dos ímpares = 1
    assert digits(10**30) == 1


def test_c25_r1():
    # [R1/invalida] Entrada não numérica (string) não é inteiro positivo; comportamento inválido
    with pytest.raises(TypeError):
        digits('235')


def test_c26_r1():
    # [R1/invalida] Entrada de tipo lista não é um inteiro positivo
    with pytest.raises(TypeError):
        digits([1, 3, 5])
