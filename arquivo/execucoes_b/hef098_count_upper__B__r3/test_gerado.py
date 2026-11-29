"""Testes gerados pela condição B (agente) para hef098_count_upper."""

import math

import pytest

from alvo import count_upper


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'aBCdEf' tem a vogal maiúscula 'E' no índice 4 (par), retorna 1
    assert count_upper('aBCdEf') == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'abcdefg' não tem vogais maiúsculas, retorna 0
    assert count_upper('abcdefg') == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'dBBE' tem 'E' maiúsculo no índice 3 (ímpar), não conta, retorna 0
    assert count_upper('dBBE') == 0


def test_c4_r1():
    # [R1/fronteira] String vazia não possui índices, retorna 0
    assert count_upper('') == 0


def test_c5_r1():
    # [R1/fronteira] Vogal maiúscula no índice 0 (par, primeiro índice) é contada
    assert count_upper('A') == 1


def test_c6_r1():
    # [R1/fronteira] Vogal maiúscula no índice 1 (ímpar) não é contada
    assert count_upper('bA') == 0


def test_c7_r1():
    # [R1/normal] Todas as vogais maiúsculas em posições pares são contadas: 'AEIOU' tem índices 0,2,4 pares com vogais, apenas os pares contam
    assert count_upper('AEIOU') == 3


def test_c8_r1():
    # [R1/normal] Consoantes maiúsculas em índices pares não são contadas
    assert count_upper('BCDFG') == 0


def test_c9_r1():
    # [R1/normal] Vogais minúsculas em índices pares não são contadas, apenas maiúsculas
    assert count_upper('aeiou') == 0


def test_c10_r1():
    # [R1/normal] Mistura: vogais maiúsculas em índices pares e ímpares, apenas as pares contam ('UUUU' -> índices 0 e 2 contam)
    assert count_upper('UUUU') == 2
