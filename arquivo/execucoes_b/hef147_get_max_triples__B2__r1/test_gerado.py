"""Testes gerados pela condição B2 (agente v2) para hef147_get_max_triples."""

import math

import pytest

from alvo import get_max_triples


def test_c1_r1():
    # [R1/normal] Exemplo da especificação: n=5 retorna 1 (único triplo (1,7,13))
    assert get_max_triples(5) == 1


def test_c2_r1():
    # [R1/fronteira] n=1: array tem um único elemento, não há triplos possíveis
    assert get_max_triples(1) == 0


def test_c3_r1():
    # [R1/fronteira] n=2: array tem dois elementos, não há triplos possíveis
    assert get_max_triples(2) == 0


def test_c4_r1():
    # [R1/fronteira] n=3: único triplo possível é (a1,a2,a3)=(1,3,7), soma 11 não é múltiplo de 3
    assert get_max_triples(3) == 0


def test_c5_r1():
    # [R1/normal] n=4: a=[1,3,7,13]; triplos com soma múltipla de 3 — verificação manual dos 4 triplos
    assert get_max_triples(4) == 0


def test_c6_r1():
    # [R1/normal] n=6: a=[1,3,7,13,21,31]; resto mod 3 = [1,0,1,1,0,1], contagem de triplos com soma múltipla de 3
    assert get_max_triples(6) == 6


def test_c7_r1():
    # [R1/normal] n=7: a[7]=43, resto mod 3 da sequência completa, verificação de contagem
    assert get_max_triples(7) == 10


def test_c8_r1():
    # [R1/normal] n=8: a[8]=57, contagem de triplos com soma múltipla de 3
    assert get_max_triples(8) == 16


def test_c9_r1():
    # [R1/normal] n=10: contagem de triplos com soma múltipla de 3 para n maior
    assert get_max_triples(10) == 36


def test_c10_r1():
    # [R1/normal] n=20: contagem de triplos com soma múltipla de 3
    assert get_max_triples(20) == 264


def test_c11_r1():
    # [R1/normal] n=50: contagem de triplos com soma múltipla de 3
    assert get_max_triples(50) == 4006


def test_c12_r1():
    # [R1/normal] n=100: contagem de triplos com soma múltipla de 3 para valor grande
    assert get_max_triples(100) == 61529


def test_c13_r1():
    # [R1/normal] n=9: contagem de triplos com soma múltipla de 3
    assert get_max_triples(9) == 28


def test_c14_r1():
    # [R1/normal] n=11: contagem de triplos com soma múltipla de 3
    assert get_max_triples(11) == 60


def test_c15_r1():
    # [R1/normal] n=12: contagem de triplos com soma múltipla de 3
    assert get_max_triples(12) == 81


def test_c16_r1():
    # [R1/normal] n=15: contagem de triplos com soma múltipla de 3
    assert get_max_triples(15) == 150


def test_c17_r1():
    # [R1/normal] n=30: contagem de triplos com soma múltipla de 3
    assert get_max_triples(30) == 1051


def test_c18_r1():
    # [R1/normal] n=5 com argumento passado como keyword
    assert get_max_triples(n=5) == 1


def test_c19_r1():
    # [R1/invalida] n=0 está fora do domínio (inteiro positivo)
    with pytest.raises(ValueError):
        get_max_triples(0)


def test_c20_r1():
    # [R1/invalida] n negativo está fora do domínio (inteiro positivo)
    with pytest.raises(ValueError):
        get_max_triples(-1)


def test_c21_r1():
    # [R1/invalida] n não inteiro (float) está fora do domínio
    with pytest.raises(TypeError):
        get_max_triples(2.5)


def test_c22_r1():
    # [R1/invalida] n do tipo string não é um inteiro positivo
    with pytest.raises(TypeError):
        get_max_triples('5')
