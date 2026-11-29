"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef106_f."""

import math

import pytest

from alvo import f


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=5 deve produzir [1, 2, 6, 24, 15]
    r = f(5)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15]


def test_c2_r1():
    # [R1/fronteira] Menor n possível (n=1): lista com apenas o índice 1, que é ímpar, logo soma de 1 a 1
    r = f(1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c3_r1():
    # [R1/fronteira] n=2: índice 1 (ímpar, soma=1) e índice 2 (par, fatorial=2)
    r = f(2)
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c4_r1():
    # [R1/fronteira] n=3: primeiro índice ímpar que soma mais de um termo (índice 3, soma=6)
    r = f(3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6]


def test_c5_r1():
    # [R1/fronteira] n=4: primeiro índice par com fatorial maior que 2 (índice 4, fatorial=24)
    r = f(4)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24]


def test_c6_r1():
    # [R1/fronteira] n=6: verifica fatorial de índice par maior (6!=720) e soma de índice ímpar (5 -> 15)
    r = f(6)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720]


def test_c7_r1():
    # [R1/normal] n=7: continua a alternância, índice 7 ímpar com soma 1..7=28
    r = f(7)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28]


def test_c8_r1():
    # [R1/normal] n=8: índice 8 par, fatorial de 8 = 40320
    r = f(8)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320]


def test_c9_r1():
    # [R1/normal] n=10: valor de referência com vários índices pares e ímpares
    r = f(10)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800]


def test_c10_r1():
    # [R1/normal] n=0: lista de tamanho zero (caso limite inferior do tamanho)
    r = f(0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/normal] n=12: índice par grande com fatorial e índice ímpar com soma, testando o comprimento da lista
    r = f(12)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600]


def test_c12_r1():
    # [R1/normal] n=15: entrada ligeiramente maior, mantendo a regra alternada
    r = f(15)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600, 91, 87178291200, 120]


def test_c13_r1():
    # [R1/normal] n passado como keyword argument, verificando que a assinatura aceita o parâmetro nomeado
    r = f(n=5)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15]


def test_c14_r1():
    # [R1/normal] n=9: índice ímpar com soma 1..9=45 e índice par anterior com fatorial 8!
    r = f(9)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45]


def test_c15_r1():
    # [R1/normal] n=11: índice ímpar 11 com soma 66, verificando a alternância em uma posição ímpar final
    r = f(11)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66]


def test_c16_r1():
    # [R1/normal] n=13: índice ímpar 13 com soma 91, mantendo a regra de par/ímpar
    r = f(13)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600, 91]


def test_c17_r1():
    # [R1/normal] n=14: índice par final 14 com fatorial 14!, testando número grande mas ainda pequeno
    r = f(14)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600, 91, 87178291200]


def test_c18_r1():
    # [R1/normal] n=20: caso maior para checar que cada posição segue a regra sem quebra
    r = f(20)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600, 91, 87178291200, 120, 20922789888000, 153, 6402373705728000, 190, 2432902008176640000]


def test_c19_r1():
    # [R1/invalida] n negativo: as regras não definem o comportamento, então o caso verifica apenas a rejeição sem asserção de conteúdo
    r = f(-1)
    assert type(r).__name__ == 'list'
    assert r == []
