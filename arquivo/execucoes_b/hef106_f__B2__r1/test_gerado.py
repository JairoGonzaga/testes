"""Testes gerados pela condição B2 (agente v2) para hef106_f."""

import math

import pytest

from alvo import f


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: f(5) produz [1, 2, 6, 24, 15]
    assert f(5) == [1, 2, 6, 24, 15]


def test_c2_r1():
    # [R1/fronteira] n=0 produz lista vazia (tamanho 0)
    assert f(0) == []


def test_c3_r1():
    # [R1/fronteira] n=1: único elemento, índice 1 é ímpar, soma de 1 até 1 = 1
    assert f(1) == [1]


def test_c4_r1():
    # [R1/fronteira] n=2: índice 1 (ímpar) = soma 1; índice 2 (par) = 2! = 2
    assert f(2) == [1, 2]


def test_c5_r1():
    # [R1/normal] n=3: índice 3 (ímpar) = 1+2+3 = 6
    assert f(3) == [1, 2, 6]


def test_c6_r1():
    # [R1/normal] n=4: índice 4 (par) = 4! = 24
    assert f(4) == [1, 2, 6, 24]


def test_c7_r1():
    # [R1/normal] n=6: índice 6 (par) = 6! = 720 e índice 5 (ímpar) = 15
    assert f(6) == [1, 2, 6, 24, 15, 720]


def test_c8_r1():
    # [R1/normal] n=7: índice 7 (ímpar) = soma 1..7 = 28
    assert f(7) == [1, 2, 6, 24, 15, 720, 28]


def test_c9_r1():
    # [R1/normal] n=8: índice 8 (par) = 8! = 40320
    assert f(8) == [1, 2, 6, 24, 15, 720, 28, 40320]


def test_c10_r1():
    # [R1/normal] n=10: índice 9 (ímpar) = 45 e índice 10 (par) = 10! = 3628800
    assert f(10) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800]


def test_c11_r1():
    # [R1/normal] Posições pares usam fatorial: índice 2 deve ser 2 (e não soma 1+2=3)
    assert f(2) == [1, 2]


def test_c12_r1():
    # [R1/normal] Posições ímpares usam soma: índice 3 deve ser 6 (e não fatorial 6, coincidência evitada com índice 5 = 15 que não é fatorial)
    assert f(5) == [1, 2, 6, 24, 15]


def test_c13_r1():
    # [R1/normal] n=9: índice 9 (ímpar) = soma 1..9 = 45
    assert f(9) == [1, 2, 6, 24, 15, 720, 28, 40320, 45]


def test_c14_r1():
    # [R1/normal] n=12: índice 11 (ímpar) = 66 e índice 12 (par) = 12! = 479001600
    assert f(12) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600]


def test_c15_r1():
    # [R1/normal] n=11: último índice ímpar 11 = soma 1..11 = 66
    assert f(11) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66]


def test_c16_r1():
    # [R1/normal] Tipo de retorno é lista (não tupla)
    assert f(4) == [1, 2, 6, 24]


def test_c17_r1():
    # [R1/normal] n=5 com valores exatos de cada posição: 1 (soma i=1), 2 (fat 2), 6 (soma 1..3), 24 (fat 4), 15 (soma 1..5)
    assert f(5) == [1, 2, 6, 24, 15]


def test_c18_r1():
    # [R1/normal] n=13: índice 13 (ímpar) = soma 1..13 = 91
    assert f(13) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600, 91]


def test_c19_r1():
    # [R1/normal] n=20: índice 20 (par) = 20! = 2432902008176640000
    assert f(20) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800, 66, 479001600, 91, 87178291200, 120, 1307674368000, 153, 20922789888000, 190, 2432902008176640000]


def test_c20_r1():
    # [R1/invalida] n negativo: lista de tamanho negativo não é possível; as regras não definem o comportamento, mas tamanho inválido deve ser rejeitado
    with pytest.raises(ValueError):
        f(-1)


def test_c21_r1():
    # [R1/invalida] n não inteiro (float): tamanho de lista deve ser inteiro
    with pytest.raises(TypeError):
        f(2.5)
