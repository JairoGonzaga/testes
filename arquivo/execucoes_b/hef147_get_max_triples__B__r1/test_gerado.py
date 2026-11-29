"""Testes gerados pela condição B (agente) para hef147_get_max_triples."""

import math

import pytest

from alvo import get_max_triples


def test_c1_r1():
    # [R1/normal] Exemplo da especificação: n=5 deve retornar 1, a única tripla válida é (1, 7, 13)
    assert get_max_triples(5) == 1


def test_c2_r1():
    # [R1/fronteira] Menor n possível (n=1): array de um único elemento não forma nenhuma tripla i<j<k, logo retorna 0
    assert get_max_triples(1) == 0


def test_c3_r1():
    # [R1/fronteira] n=2: array tem apenas dois elementos, não há tripla possível, retorna 0
    assert get_max_triples(2) == 0


def test_c4_r1():
    # [R1/fronteira] n=3: única tripla possível é (a[1], a[2], a[3]) = (1, 3, 7), soma 11 não é múltiplo de 3, retorna 0
    assert get_max_triples(3) == 0


def test_c5_r1():
    # [R1/normal] n=4: array [1, 3, 7, 13]; triplas com soma múltipla de 3: (1,3,7)=11 não, (1,3,13)=17 não, (1,7,13)=21 sim, (3,7,13)=23 não; retorna 1
    assert get_max_triples(4) == 1


def test_c6_r1():
    # [R1/normal] n=6: verifica contagem de triplas com soma múltipla de 3 para um array maior, conforme o cálculo de a[i] = i*i - i + 1 para i de 1 a 6 (valores 1,3,7,13,21,31)
    assert get_max_triples(6) == 8


def test_c7_r1():
    # [R1/normal] n=10: caso de valor maior para verificar a contagem de triplas com soma múltipla de 3 sobre o array de 10 elementos
    assert get_max_triples(10) == 36


def test_c8_r1():
    # [R1/invalida] n=0 está fora do domínio, pois a especificação define n como inteiro positivo
    with pytest.raises(ValueError):
        get_max_triples(0)


def test_c9_r1():
    # [R1/invalida] n negativo está fora do domínio, pois a especificação define n como inteiro positivo
    with pytest.raises(ValueError):
        get_max_triples(-3)
