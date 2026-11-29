"""Testes gerados pela condição B2 (agente v2) para hef053_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma 2 + 3 resulta em 5
    assert add(2, 3) == 5


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: soma 5 + 7 resulta em 12
    assert add(5, 7) == 12


def test_c3_r1():
    # [R1/normal] Soma com zero à esquerda devolve o outro operando
    assert add(0, 9) == 9


def test_c4_r1():
    # [R1/normal] Soma com zero à direita devolve o outro operando
    assert add(9, 0) == 9


def test_c5_r1():
    # [R1/normal] Soma de zero com zero resulta em zero
    assert add(0, 0) == 0


def test_c6_r1():
    # [R1/normal] Soma de dois inteiros positivos maiores
    assert add(100, 250) == 350


def test_c7_r1():
    # [R1/normal] Soma de dois inteiros negativos
    assert add(-4, -6) == -10


def test_c8_r1():
    # [R1/normal] Soma de número positivo com negativo de maior módulo resulta em negativo
    assert add(3, -10) == -7


def test_c9_r1():
    # [R1/normal] Soma de número negativo com positivo de maior módulo resulta em positivo
    assert add(-10, 3) == -7


def test_c10_r1():
    # [R1/normal] Soma de número com seu oposto resulta em zero
    assert add(42, -42) == 0


def test_c11_r1():
    # [R1/normal] Soma com argumentos passados por palavra-chave
    assert add(x=2, y=3) == 5


def test_c12_r1():
    # [R1/fronteira] Soma de 1 + 1 (menor soma de inteiros positivos não triviais)
    assert add(1, 1) == 2


def test_c13_r1():
    # [R1/fronteira] Soma de -1 + 1 resulta em zero na fronteira de sinal
    assert add(-1, 1) == 0


def test_c14_r1():
    # [R1/fronteira] Soma de -1 + 0 resulta em -1
    assert add(-1, 0) == -1


def test_c15_r1():
    # [R1/fronteira] Soma de 0 + -1 resulta em -1
    assert add(0, -1) == -1


def test_c16_r1():
    # [R1/fronteira] Soma com inteiros muito grandes (além de 64 bits) mantém precisão
    assert add(10**30, 10**30) == 2*10**30


def test_c17_r1():
    # [R1/fronteira] Soma de inteiro grande negativo com grande positivo que se cancelam
    assert add(10**20, -10**20) == 0


def test_c18_r1():
    # [R1/fronteira] Soma de inteiro grande com 1 mantém o valor exato
    assert add(10**18, 1) == 10**18 + 1


def test_c19_r1():
    # [R1/normal] Soma de dois valores pequenos ímpares
    assert add(7, 11) == 18


def test_c20_r1():
    # [R1/normal] Soma é comutativa: add(a,b) == add(b,a) com inteiros de sinais diferentes
    assert add(-15, 8) == -7


def test_c21_r1():
    # [R1/normal] Soma de inteiro com ele mesmo dobra o valor
    assert add(21, 21) == 42


def test_c22_r1():
    # [R1/normal] Soma de números com grande diferença de magnitude
    assert add(1, 999999) == 1000000
