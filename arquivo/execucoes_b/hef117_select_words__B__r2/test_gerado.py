"""Testes gerados pela condição B (agente) para hef117_select_words."""

import math

import pytest

from alvo import select_words


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: palavra com exatamente 4 consoantes em 'Mary had a little lamb'
    assert select_words('Mary had a little lamb', 4) == ['little']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: duas palavras com 3 consoantes, na ordem em que aparecem
    assert select_words('Mary had a little lamb', 3) == ['Mary', 'lamb']


def test_c3_r1():
    # [R1/normal] Nenhuma palavra com exatamente 2 consoantes resulta em lista vazia
    assert select_words('simple white space', 2) == []


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'world' tem 4 consoantes
    assert select_words('Hello world', 4) == ['world']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 'Uncle' tem 3 consoantes, 'sam' tem 2
    assert select_words('Uncle sam', 3) == ['Uncle']


def test_c6_r1():
    # [R1/fronteira] String vazia retorna lista vazia
    assert select_words('', 3) == []


def test_c7_r1():
    # [R1/fronteira] n igual a zero seleciona palavras sem consoantes (apenas vogais)
    assert select_words('aei oo bcd', 0) == ['aei', 'oo']


def test_c8_r1():
    # [R1/fronteira] Palavra com exatamente n consoantes é incluída (limite inferior de consoantes igual a n)
    assert select_words('bcd', 3) == ['bcd']


def test_c9_r1():
    # [R1/fronteira] Palavra com n-1 consoantes não é incluída
    assert select_words('bc', 3) == []


def test_c10_r1():
    # [R1/fronteira] Palavra com n+1 consoantes não é incluída
    assert select_words('bcdf', 3) == []


def test_c11_r1():
    # [R1/normal] Maiúsculas e minúsculas são contadas igualmente como consoantes
    assert select_words('BCD bcd', 3) == ['BCD', 'bcd']


def test_c12_r1():
    # [R1/normal] Vogais (a, e, i, o, u) não contam como consoantes, inclusive em maiúsculas
    assert select_words('AEIOU', 0) == ['AEIOU']


def test_c13_r1():
    # [R1/normal] Ordem de aparecimento das palavras é preservada na saída
    assert select_words('world Hello', 4) == ['world']


def test_c14_r1():
    # [R1/normal] Espaços múltiplos entre palavras não geram palavras vazias na saída
    assert select_words('bcd   fgh', 3) == ['bcd', 'fgh']


def test_c15_r1():
    # [R1/fronteira] String somente com espaços não produz palavras, retorna lista vazia
    assert select_words('   ', 0) == []
