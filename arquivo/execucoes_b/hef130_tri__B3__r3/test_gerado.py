"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef130_tri."""

import math

import pytest

from alvo import tri


def test_c1_r1():
    # [R1/normal] n=0 retorna apenas tri(0)? Entrada mínima do domínio (não-negativo), n=0 é par: verifica a fronteira inferior
    r = tri(0)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c2_r1():
    # [R1/fronteira] n=1 (primeiro valor ímpar, caso base tri(1)=3)
    r = tri(1)
    assert type(r).__name__ == 'list'
    assert r == [1, 3]


def test_c3_r1():
    # [R1/normal] n=2 (primeiro par com n>0, tri(2)=1+2/2=2)
    r = tri(2)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2]


def test_c4_r1():
    # [R1/normal] n=3 é o exemplo da docstring: esperado [1, 3, 2, 8]
    r = tri(3)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8]


def test_c5_r1():
    # [R1/normal] n=4 (par), exercita tri(4)=1+4/2=3 e a lista sequencial
    r = tri(4)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3]


def test_c6_r1():
    # [R1/normal] n=5 (ímpar), exercita a recorrência tri(n-1)+tri(n-2)+tri(n+1) com n+1 já calculado
    r = tri(5)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15]


def test_c7_r1():
    # [R1/normal] n=6 (par), verifica tri(6)=1+6/2=4 dentro da sequência
    r = tri(6)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4]


def test_c8_r1():
    # [R1/normal] n=7 (ímpar), verifica recorrência em posição ímpar mais avançada
    r = tri(7)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24]


def test_c9_r1():
    # [R1/normal] n=8 (par), verifica tri(8)=1+8/2=5
    r = tri(8)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5]


def test_c10_r1():
    # [R1/normal] n=9 (ímpar), verifica recorrência com vizinhos pares e ímpares
    r = tri(9)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35]


def test_c11_r1():
    # [R1/normal] n=10 (par), verifica tri(10)=1+10/2=6
    r = tri(10)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6]


def test_c12_r1():
    # [R1/normal] n=11 (ímpar), verifica recorrência em ímpar de ordem maior
    r = tri(11)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48]


def test_c13_r1():
    # [R1/fronteira] n=12 (par), limite superior de um caso ainda pequeno e fácil de conferir
    r = tri(12)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7]


def test_c14_r1():
    # [R1/normal] n=13 (ímpar), confirma o comprimento n+1=14 da lista e a recorrência
    r = tri(13)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63]


def test_c15_r1():
    # [R1/normal] n=15 (ímpar), verifica recorrência em ímpar com n+1 par ao final
    r = tri(15)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63, 8, 80]


def test_c16_r1():
    # [R1/normal] n=20 (par), verifica sequência mais longa com termos pares intercalados
    r = tri(20)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63, 8, 80, 9, 99, 10, 120, 11]


def test_c17_r1():
    # [R1/fronteira] n=21 (ímpar), fronteira de ímpar logo após um par de referência
    r = tri(21)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63, 8, 80, 9, 99, 10, 120, 11, 143]


def test_c18_r1():
    # [R1/invalida] n negativo está fora do domínio (não-negativo); as regras não definem o resultado
    r = tri(-1)
    assert type(r).__name__ == 'list'
    assert r == []
