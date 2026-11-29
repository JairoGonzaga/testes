"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef106_f."""

import math

import pytest

from alvo import f


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=5 produz [1, 2, 6, 24, 15]
    r = f(5)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15]


def test_c2_r1():
    # [R1/normal] n=1: único elemento, índice 1 é ímpar, soma de 1 a 1
    r = f(1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c3_r1():
    # [R1/fronteira] n=0: lista vazia (tamanho zero)
    r = f(0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] n=2: índice 1 ímpar (soma=1), índice 2 par (fatorial=2)
    r = f(2)
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c5_r1():
    # [R1/normal] n=3: índice 3 ímpar, soma de 1 a 3 = 6
    r = f(3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6]


def test_c6_r1():
    # [R1/normal] n=4: índice 4 par, fatorial de 4 = 24
    r = f(4)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24]


def test_c7_r1():
    # [R1/normal] n=6: primeiro índice par com fatorial maior, verifica 720
    r = f(6)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720]


def test_c8_r1():
    # [R1/normal] n=7: índice ímpar 7 com soma de 1 a 7 = 28
    r = f(7)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28]


def test_c9_r1():
    # [R1/normal] n=8: índice par 8, fatorial de 8 = 40320
    r = f(8)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320]


def test_c10_r1():
    # [R1/normal] n=10: verifica alternância em lista mais longa
    r = f(10)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800]


def test_c12_r1():
    # [R1/fronteira] Transição par/ímpar no limite do índice 5 (ímpar, soma=15) com n=5 já coberto; aqui n=9 valida o índice 9 ímpar (soma=45)
    r = f(9)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45]


def test_c13_r1():
    # [R1/normal] n=11: valida tamanho ímpar maior com índice 11 (soma=66)
    r = f(11)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66]


def test_c14_r1():
    # [R1/normal] n=12: último índice par em faixa maior, fatorial de 12
    r = f(12)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600]


def test_c15_r1():
    # [R1/normal] n=15: teste de faixa maior com mistura de pares e ímpares
    r = f(15)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600, 91, 87178291200, 120]


def test_c16_r1():
    # [R1/normal] n=20: faixa maior, verifica consistência do índice 20 (par, fatorial grande)
    r = f(20)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600, 91, 87178291200, 120, 20922789888000, 153, 6402373705728000, 190, 2432902008176640000]


def test_c17_r1():
    # [R1/invalida] n negativo: fora do domínio, regras não definem comportamento; entrada mantida para avaliar tratamento
    r = f(-1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c21_r1():
    # [R1/normal] Chamada com argumento nomeado n=5 para validar aceitação por palavra-chave
    r = f(n=5)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15]


def test_c22_r1():
    # [R1/normal] n=3 com kwargs explícitos, mesmo resultado esperado que posicional
    r = f(n=3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6]
