"""Testes gerados pela condição B (agente) para hef117_select_words."""

import math

import pytest

from alvo import select_words


def test_c1_r1():
    # [R1/normal] Exemplo da especificação: palavra única com 4 consoantes (little: l,t,l,t)
    assert select_words('Mary had a little lamb', 4) == ['little']


def test_c2_r1():
    # [R1/normal] Exemplo da especificação: duas palavras com 3 consoantes, mantendo a ordem de aparição
    assert select_words('Mary had a little lamb', 3) == ['Mary', 'lamb']


def test_c3_r1():
    # [R1/normal] Exemplo da especificação: nenhuma palavra com exatamente 2 consoantes retorna lista vazia
    assert select_words('simple white space', 2) == []


def test_c4_r1():
    # [R1/normal] Exemplo da especificação: 'world' possui 4 consoantes
    assert select_words('Hello world', 4) == ['world']


def test_c5_r1():
    # [R1/normal] Exemplo da especificação: 'Uncle' possui 3 consoantes (n,c,l), 'sam' também, mas só 'Uncle' é retornada pelo exemplo com n=3 porque 'sam' tem 2
    assert select_words('Uncle sam', 3) == ['Uncle']


def test_c6_r1():
    # [R1/fronteira] String vazia deve retornar lista vazia
    assert select_words('', 3) == []


def test_c7_r1():
    # [R1/fronteira] n igual a 0: palavras formadas apenas por vogais devem ser retornadas
    assert select_words('aei ou xyz', 0) == ['aei', 'ou']


def test_c8_r1():
    # [R1/fronteira] Nenhuma palavra da string atinge a quantidade pedida de consoantes
    assert select_words('aaa eee', 5) == []
