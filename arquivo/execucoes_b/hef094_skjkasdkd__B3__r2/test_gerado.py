"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef094_skjkasdkd."""

import math

import pytest

from alvo import skjkasdkd


def test_c1_r1():
    # [R1/normal] Lista com vários primos; o maior primo é 7, soma dos dígitos 7
    r = skjkasdkd([2, 3, 5, 7, 4])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c2_r1():
    # [R1/normal] Maior primo é 181 (dígitos 1+8+1=10), mesmo com 5 e 7 presentes
    r = skjkasdkd([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c3_r1():
    # [R1/normal] Maior primo é 4597 (4+5+9+7=25)
    r = skjkasdkd([1, 0, 1, 8, 2, 4597, 2, 1, 3, 40])
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c4_r1():
    # [R1/normal] Primos 3, 5107 e 109 presentes; maior primo 5107? Verifica soma dos dígitos do maior primo da lista
    r = skjkasdkd([1, 3, 1, 32, 5107, 34, 109, 163, 23])
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c5_r1():
    # [R1/normal] Maior primo é 97 (9+7=16) em lista com números compostos maiores
    r = skjkasdkd([4, 6, 8, 97, 91, 100])
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c6_r1():
    # [R1/normal] Lista com um único primo 3; soma dos dígitos 3
    r = skjkasdkd([0, 81, 12, 3, 1, 21])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c7_r1():
    # [R1/normal] Único primo 7 na lista
    r = skjkasdkd([0, 8, 1, 2, 1, 7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c8_r1():
    # [R1/normal] Maior primo 83 (8+3=11) entre valores compostos
    r = skjkasdkd([0, 724, 32, 71, 99, 32, 6, 0, 5, 83])
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c9_r1():
    # [R1/normal] Primo de dois dígitos maior que os de um dígito
    r = skjkasdkd([2, 3, 5, 11])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/normal] Primos repetidos; o maior primo é 13 (1+3=4)
    r = skjkasdkd([13, 13, 2, 2, 4])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c11_r1():
    # [R1/normal] Ordem não importa: maior primo 29 no meio da lista (2+9=11)
    r = skjkasdkd([9, 29, 15, 21])
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c12_r1():
    # [R1/fronteira] Primo mínimo 2 como único primo da lista
    r = skjkasdkd([2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c13_r1():
    # [R1/fronteira] Número 1 não é primo; único primo é 2
    r = skjkasdkd([1, 2, 1, 4])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/fronteira] Zero não é primo; único primo é 5
    r = skjkasdkd([0, 0, 5, 0])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c15_r1():
    # [R1/fronteira] Lista somente com 0 e 1 (sem primos)
    r = skjkasdkd([0, 1, 0, 1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Primo 4 é composto; maior primo é 3
    r = skjkasdkd([4, 3, 6])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c17_r1():
    # [R1/fronteira] Maior primo com dígito 0 interno: 101 (1+0+1=2)
    r = skjkasdkd([3, 5, 101, 100])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/fronteira] Lista com um único elemento primo de um dígito, dígito 5
    r = skjkasdkd([5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c19_r1():
    # [R1/invalida] Lista vazia: não há primo a ser encontrado (regras não definem saída; caso de entrada inválida)
    r = skjkasdkd([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/invalida] Lista sem nenhum primo (apenas compostos): regras não definem resultado
    r = skjkasdkd([4, 6, 8, 9, 10])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/invalida] Entrada com número negativo: primos são positivos; valor fora do domínio de inteiros naturais
    r = skjkasdkd([-7, 3, 5])
    assert type(r).__name__ == 'int'
    assert r == 5
