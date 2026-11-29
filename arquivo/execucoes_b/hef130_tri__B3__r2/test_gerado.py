"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef130_tri."""

import math

import pytest

from alvo import tri


def test_c1_r1():
    # [R1/normal] n=0 retorna apenas tri(0)=[1] (caso base da sequência, n+1 elementos)
    r = tri(0)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c2_r1():
    # [R1/fronteira] n=1 é o primeiro valor definido pela recorrência: tri(1)=3, retorna [1, 3]
    r = tri(1)
    assert type(r).__name__ == 'list'
    assert r == [1, 3]


def test_c3_r1():
    # [R1/normal] n=2 par: tri(2)=1+2/2=2, retorna [1,3,2]
    r = tri(2)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2]


def test_c4_r1():
    # [R1/normal] n=3 exemplo da docstring: retorna [1,3,2,8]
    r = tri(3)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8]


def test_c5_r1():
    # [R1/normal] n=4 par: tri(4)=1+4/2=3, retorna [1,3,2,8,3]
    r = tri(4)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3]


def test_c6_r1():
    # [R1/normal] n=5 ímpar: exercita a recorrência com tri(6) (par) para o termo seguinte
    r = tri(5)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15]


def test_c7_r1():
    # [R1/normal] n=6 par, verifica o cálculo 1+n/2 para outro valor par
    r = tri(6)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4]


def test_c8_r1():
    # [R1/normal] n=7 ímpar, verifica a recorrência em posição ímpar mais avançada
    r = tri(7)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24]


def test_c9_r1():
    # [R1/normal] n=8 par, verifica o tamanho da lista (n+1=9 elementos) e o termo par final
    r = tri(8)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5]


def test_c10_r1():
    # [R1/normal] n=9 ímpar, verifica a recorrência com termos já calculados
    r = tri(9)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35]


def test_c11_r1():
    # [R1/normal] n=10 par, verifica tri(10)=1+10/2=6 como último elemento
    r = tri(10)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6]


def test_c12_r1():
    # [R1/normal] n=11 ímpar, verifica a recorrência com dependência do termo n+1 par
    r = tri(11)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48]


def test_c13_r1():
    # [R1/normal] n=12 par, verifica a fórmula par em valor maior
    r = tri(12)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7]


def test_c14_r1():
    # [R1/normal] n=15 ímpar, verifica a recorrência em faixa maior de valores
    r = tri(15)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63, 8, 80]


def test_c16_r1():
    # [R1/fronteira] n=20 par, fronteira de tamanho da lista (21 elementos) com termo par
    r = tri(20)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63, 8, 80, 9, 99, 10, 120, 11]


def test_c17_r1():
    # [R1/invalida] n negativo está fora do domínio (inteiro não negativo); entrada inválida definida pela assinatura/regras
    r = tri(-1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c20_r1():
    # [R1/normal] n=13 ímpar, caso adicional de recorrência com dois termos pares vizinhos
    r = tri(13)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63]
