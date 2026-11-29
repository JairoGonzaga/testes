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
    # [R1/fronteira] Menor n possível: array com apenas 1 elemento não forma nenhuma tripla
    r = get_max_triples(1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/fronteira] n=2: apenas 2 elementos, insuficiente para formar tripla (i<j<k)
    r = get_max_triples(2)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/fronteira] n=3: menor n que permite exatamente uma tripla (i=1,j=2,k=3)
    r = get_max_triples(3)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] n=4: array [1,3,7,13]; verificar contagem de triplas múltiplas de 3
    r = get_max_triples(4)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] n=6: array de tamanho maior, contagem de triplas válidas
    r = get_max_triples(6)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/normal] n=7: contagem de triplas com array um pouco maior
    r = get_max_triples(7)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c8_r1():
    # [R1/normal] n=8: contagem de triplas com array de tamanho intermediário
    r = get_max_triples(8)
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c9_r1():
    # [R1/normal] n=9: contagem de triplas com mais elementos, verifica combinações i<j<k
    r = get_max_triples(9)
    assert type(r).__name__ == 'int'
    assert r == 21


def test_c10_r1():
    # [R1/normal] n=10: contagem de triplas com array de tamanho 10
    r = get_max_triples(10)
    assert type(r).__name__ == 'int'
    assert r == 36


def test_c11_r1():
    # [R1/normal] n=11: contagem de triplas com array de tamanho 11
    r = get_max_triples(11)
    assert type(r).__name__ == 'int'
    assert r == 39


def test_c12_r1():
    # [R1/normal] n=12: contagem de triplas com array de tamanho 12
    r = get_max_triples(12)
    assert type(r).__name__ == 'int'
    assert r == 60


def test_c13_r1():
    # [R1/normal] n=13: contagem de triplas com array de tamanho 13
    r = get_max_triples(13)
    assert type(r).__name__ == 'int'
    assert r == 88


def test_c14_r1():
    # [R1/normal] n=15: contagem de triplas com array de tamanho 15
    r = get_max_triples(15)
    assert type(r).__name__ == 'int'
    assert r == 130


def test_c15_r1():
    # [R1/normal] n=20: contagem de triplas com array de tamanho 20
    r = get_max_triples(20)
    assert type(r).__name__ == 'int'
    assert r == 321


def test_c16_r1():
    # [R1/normal] n=25: contagem de triplas com array de tamanho 25
    r = get_max_triples(25)
    assert type(r).__name__ == 'int'
    assert r == 736


def test_c17_r1():
    # [R1/normal] n=30: contagem de triplas com array de tamanho 30
    r = get_max_triples(30)
    assert type(r).__name__ == 'int'
    assert r == 1260


def test_c18_r1():
    # [R1/invalida] n=0: fora do domínio (inteiro positivo), array vazio
    r = get_max_triples(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/invalida] n negativo: fora do domínio (inteiro positivo)
    r = get_max_triples(-1)
    assert type(r).__name__ == 'int'
    assert r == 0
