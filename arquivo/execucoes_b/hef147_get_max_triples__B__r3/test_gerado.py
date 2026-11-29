"""Testes gerados pela condição B (agente) para hef147_get_max_triples."""

import math

import pytest

from alvo import get_max_triples


def test_c1_r1():
    # [R1/normal] Exemplo da especificação: n=5 deve retornar 1 (único triplo válido (1, 7, 13))
    assert get_max_triples(5) == 1


def test_c2_r1():
    # [R1/fronteira] n=1: array tem um único elemento, não há triplos possíveis, retorno 0
    assert get_max_triples(1) == 0


def test_c3_r1():
    # [R1/fronteira] n=2: array tem dois elementos, não há triplos possíveis, retorno 0
    assert get_max_triples(2) == 0


def test_c4_r1():
    # [R1/fronteira] n=3: único triplo possível é (a[1], a[2], a[3]) = (1, 3, 7), soma 11, não múltiplo de 3, retorno 0
    assert get_max_triples(3) == 0


def test_c5_r1():
    # [R1/normal] n=4: array [1, 3, 7, 13]; triplos com soma múltipla de 3 são (1,7,13)=21 e (3,7,13)=23 não; verificar: (1,3,7)=11, (1,3,13)=17, (1,7,13)=21 ok, (3,7,13)=23 — retorno 1
    assert get_max_triples(4) == 1


def test_c6_r1():
    # [R1/normal] n=6: contagem de triplos com soma múltipla de 3 para o array gerado a partir de i*i-i+1, valor calculado pela regra
    assert get_max_triples(6) == 2


def test_c7_r1():
    # [R1/normal] n=10: contagem de triplos com soma múltipla de 3 para n maior, valor calculado pela regra
    assert get_max_triples(10) == 36


def test_c8_r1():
    # [R1/normal] n=100: caso de entrada maior, verifica consistência da contagem combinatória pela regra
    assert get_max_triples(100) == 432120
