"""Testes gerados pela condição B (agente) para hef106_f."""

import math

import pytest

from alvo import f


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: f(5) deve retornar [1, 2, 6, 24, 15] (índices pares usam fatorial, ímpares usam soma 1..i)
    assert f(5) == [1, 2, 6, 24, 15]


def test_c2_r1():
    # [R1/fronteira] n = 0 deve retornar lista vazia (tamanho n = 0)
    assert f(0) == []


def test_c3_r1():
    # [R1/fronteira] n = 1: apenas o índice 1 (ímpar), soma de 1 até 1 = 1
    assert f(1) == [1]


def test_c4_r1():
    # [R1/normal] n = 2: índice 1 (soma 1..1 = 1) e índice 2 (fatorial 2! = 2)
    assert f(2) == [1, 2]


def test_c5_r1():
    # [R1/normal] n = 3: índice 3 (ímpar) recebe soma 1+2+3 = 6
    assert f(3) == [1, 2, 6]


def test_c6_r1():
    # [R1/normal] n = 4: índice 4 (par) recebe fatorial 4! = 24
    assert f(4) == [1, 2, 6, 24]


def test_c7_r1():
    # [R1/normal] n = 6: verifica fatorial de 6 (720) em índice par e soma 1..5 (15) em ímpar
    assert f(6) == [1, 2, 6, 24, 15, 720]


def test_c8_r1():
    # [R1/normal] n = 7: índice 7 (ímpar) recebe soma 1..7 = 28
    assert f(7) == [1, 2, 6, 24, 15, 720, 28]
