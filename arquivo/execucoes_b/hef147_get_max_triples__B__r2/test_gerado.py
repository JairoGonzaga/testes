"""Testes gerados pela condição B (agente) para hef147_get_max_triples."""

import math

import pytest

from alvo import get_max_triples


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=5 deve retornar 1 (única tripla válida (1,7,13))
    assert get_max_triples(5) == 1


def test_c2_r1():
    # [R1/fronteira] n=1: array tem um único elemento, não há triplas possíveis
    assert get_max_triples(1) == 0


def test_c3_r1():
    # [R1/fronteira] n=2: array tem dois elementos, não há triplas i<j<k possíveis
    assert get_max_triples(2) == 0


def test_c4_r1():
    # [R1/fronteira] n=3: única tripla possível é (a1,a2,a3)=(1,3,7), soma 11, não múltipla de 3
    assert get_max_triples(3) == 0


def test_c5_r1():
    # [R1/normal] n=4: a=[1,3,7,13]; triplas (1,3,7)=11, (1,3,13)=17, (1,7,13)=21 (múltiplo de 3), (3,7,13)=23; resultado 1
    assert get_max_triples(4) == 1


def test_c6_r1():
    # [R1/normal] n=6: a=[1,3,7,13,21,31]; conta de triplas cujo valor módulo 3 soma zero, deve ser 2 (aplicando a fórmula a[i] mod 3 e combinações)
    assert get_max_triples(6) == 2


def test_c7_r1():
    # [R1/invalida] n zero não é inteiro positivo, fora do domínio definido pela regra
    with pytest.raises(ValueError):
        get_max_triples(0)


def test_c8_r1():
    # [R1/invalida] n negativo não é inteiro positivo, fora do domínio definido pela regra
    with pytest.raises(ValueError):
        get_max_triples(-3)
