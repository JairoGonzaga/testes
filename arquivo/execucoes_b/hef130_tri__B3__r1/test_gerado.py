"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef130_tri."""

import math

import pytest

from alvo import tri


def test_c1_r1():
    # [R1/normal] n=0: deve retornar apenas o primeiro termo tri(0)=[1]
    r = tri(0)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c2_r1():
    # [R1/fronteira] n=1 (primeiro valor de base tri(1)=3): lista com tri(0) e tri(1)
    r = tri(1)
    assert type(r).__name__ == 'list'
    assert r == [1, 3]


def test_c3_r1():
    # [R1/normal] n=2: caso par tri(2)=1+2/2=2, exemplo da docstring
    r = tri(2)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2]


def test_c4_r1():
    # [R1/normal] n=3: exemplo da docstring tri(3)=[1,3,2,8]
    r = tri(3)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8]


def test_c5_r1():
    # [R1/normal] n=4: caso par tri(4)=1+4/2=3, exemplo da docstring
    r = tri(4)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3]


def test_c6_r1():
    # [R1/normal] n=5: primeiro ímpar após a base, usa tri(4), tri(5-1), tri(5-2) e tri(6)
    r = tri(5)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15]


def test_c7_r1():
    # [R1/normal] n=6: termo par maior, verifica a fórmula 1+n/2
    r = tri(6)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4]


def test_c8_r1():
    # [R1/normal] n=7: ímpar com dependência recursiva de tri(8)
    r = tri(7)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24]


def test_c9_r1():
    # [R1/normal] n=8: par, tri(8)=1+8/2=5
    r = tri(8)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5]


def test_c10_r1():
    # [R1/normal] n=9: ímpar, sequência crescendo em tamanho
    r = tri(9)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35]


def test_c11_r1():
    # [R1/normal] n=10: par, tri(10)=1+10/2=6
    r = tri(10)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6]


def test_c12_r1():
    # [R1/normal] n=11: ímpar, verifica coerência do cálculo recursivo
    r = tri(11)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48]


def test_c13_r1():
    # [R1/normal] n=12: par, tri(12)=1+12/2=7
    r = tri(12)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7]


def test_c14_r1():
    # [R1/normal] n=15: ímpar mais distante, cobre múltiplas recursões
    r = tri(15)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63, 8, 80]


def test_c15_r1():
    # [R1/fronteira] n=20: par, limite superior de valores pequenos
    r = tri(20)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63, 8, 80, 9, 99, 10, 120, 11]


def test_c19_r1():
    # [R1/invalida] Entrada negativa está fora do domínio (inteiro não negativo)
    r = tri(-1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c21_r1():
    # [R1/normal] n=13: ímpar, verifica termo intermediário da sequência
    r = tri(13)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63]


def test_c22_r1():
    # [R1/normal] n=16: par, tri(16)=1+16/2=9
    r = tri(16)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63, 8, 80, 9]
