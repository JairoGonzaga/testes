"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef147_get_max_triples."""

import math

import pytest

from alvo import get_max_triples


def test_c1_r1():
    # [R1/normal] Exemplo da especificação: n=5 deve resultar em 1 tripla válida
    r = get_max_triples(5)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/fronteira] n=1: array com um único elemento, nenhuma tripla possível
    r = get_max_triples(1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/fronteira] n=2: array com dois elementos, ainda não há tripla possível
    r = get_max_triples(2)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/fronteira] n=3: primeiro caso com exatamente uma tripla candidata (i<j<k com 3 elementos)
    r = get_max_triples(3)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/fronteira] n=4: menor n em que há mais de uma tripla candidata
    r = get_max_triples(4)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] n=6: verifica a contagem em um array de tamanho intermediário
    r = get_max_triples(6)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/normal] n=7: contagem para um array um pouco maior
    r = get_max_triples(7)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c8_r1():
    # [R1/normal] n=8: contagem de triplas com soma múltipla de 3 em array de tamanho 8
    r = get_max_triples(8)
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c9_r1():
    # [R1/normal] n=9: caso intermediário para verificar a regra de soma múltipla de 3
    r = get_max_triples(9)
    assert type(r).__name__ == 'int'
    assert r == 21


def test_c10_r1():
    # [R1/normal] n=10: contagem em array de tamanho 10
    r = get_max_triples(10)
    assert type(r).__name__ == 'int'
    assert r == 36


def test_c11_r1():
    # [R1/normal] n=12: verifica a regra com array de tamanho maior e múltiplo de 3
    r = get_max_triples(12)
    assert type(r).__name__ == 'int'
    assert r == 60


def test_c12_r1():
    # [R1/normal] n=15: contagem em array de tamanho 15
    r = get_max_triples(15)
    assert type(r).__name__ == 'int'
    assert r == 130


def test_c13_r1():
    # [R1/normal] n=20: contagem em array de tamanho 20, ainda com entrada pequena
    r = get_max_triples(20)
    assert type(r).__name__ == 'int'
    assert r == 321


def test_c14_r1():
    # [R1/normal] n=25: caso maior para checar consistência da contagem
    r = get_max_triples(25)
    assert type(r).__name__ == 'int'
    assert r == 736


def test_c15_r1():
    # [R1/normal] n=30: contagem em array de tamanho 30
    r = get_max_triples(30)
    assert type(r).__name__ == 'int'
    assert r == 1260


def test_c16_r1():
    # [R1/normal] n=50: contagem em array de tamanho 50
    r = get_max_triples(50)
    assert type(r).__name__ == 'int'
    assert r == 6136


def test_c17_r1():
    # [R1/normal] n=100: contagem em array de tamanho 100 ainda rápida de executar
    r = get_max_triples(100)
    assert type(r).__name__ == 'int'
    assert r == 53361


def test_c18_r1():
    # [R1/normal] n=7 passado como argumento nomeado, verifica que a assinatura aceita kwargs
    r = get_max_triples(n=7)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c19_r1():
    # [R1/invalida] n=0: fora do domínio (n deve ser inteiro positivo)
    r = get_max_triples(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/invalida] n negativo: fora do domínio (n deve ser inteiro positivo)
    r = get_max_triples(-3)
    assert type(r).__name__ == 'int'
    assert r == 0
