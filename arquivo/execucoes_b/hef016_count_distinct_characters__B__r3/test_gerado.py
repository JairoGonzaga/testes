"""Testes gerados pela condição B (agente) para hef016_count_distinct_characters."""

import math

import pytest

from alvo import count_distinct_characters


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: letras repetidas em caixas diferentes contam como o mesmo caractere (x, y, z)
    assert count_distinct_characters('xyzXYZ') == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'J', 'e', 'r', 'y' distintos (o 'r' repetido conta uma vez)
    assert count_distinct_characters('Jerry') == 4


def test_c3_r1():
    # [R1/fronteira] String vazia não consiste de nenhum caractere distinto
    assert count_distinct_characters('') == 0


def test_c4_r1():
    # [R1/fronteira] Um único caractere resulta em contagem 1
    assert count_distinct_characters('a') == 1


def test_c5_r1():
    # [R1/normal] Todos os caracteres repetidos em caixa alternada resultam em contagem 1
    assert count_distinct_characters('aAaAaA') == 1


def test_c6_r1():
    # [R1/normal] Caracteres todos distintos e em minúsculas resultam na própria quantidade
    assert count_distinct_characters('abcdef') == 6


def test_c7_r1():
    # [R1/normal] Maiúsculas e minúsculas de todas as letras do alfabeto contam como 26 caracteres distintos
    assert count_distinct_characters('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ') == 26


def test_c8_r1():
    # [R1/normal] Espaços e pontuação são caracteres e contam como distintos quando diferentes
    assert count_distinct_characters('a b, a!') == 5
