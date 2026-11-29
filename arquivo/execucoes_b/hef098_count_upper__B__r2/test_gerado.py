"""Testes gerados pela condição B (agente) para hef098_count_upper."""

import math

import pytest

from alvo import count_upper


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'aBCdEf' tem a vogal maiúscula 'E' no índice 4 (par), retorna 1
    assert count_upper('aBCdEf') == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'abcdefg' não possui vogais maiúsculas, retorna 0
    assert count_upper('abcdefg') == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'dBBE' tem 'E' maiúsculo no índice 3 (ímpar), não conta, retorna 0
    assert count_upper('dBBE') == 0


def test_c4_r1():
    # [R1/fronteira] String vazia não possui caracteres, retorna 0
    assert count_upper('') == 0


def test_c5_r1():
    # [R1/fronteira] Única vogal maiúscula no índice 0 (par), retorna 1
    assert count_upper('A') == 1


def test_c6_r1():
    # [R1/fronteira] Única vogal maiúscula no índice 1 (ímpar), retorna 0
    assert count_upper('bA') == 0


def test_c7_r1():
    # [R1/normal] Todas as vogais maiúsculas em índices pares ('AEIOU' nos índices 0,2,4,6,8), retorna 3 (A, I, U)
    assert count_upper('AEIOU') == 3


def test_c8_r1():
    # [R1/normal] Vogais maiúsculas apenas em índices ímpares ('EIOU' em 1,3,5,7 sem nenhuma em par), retorna 0
    assert count_upper('bEcIdOfU') == 0


def test_c9_r1():
    # [R1/normal] Consoantes maiúsculas em índices pares não contam, retorna 0
    assert count_upper('BCDFG') == 0


def test_c10_r1():
    # [R1/normal] Vogais minúsculas em índice par não contam, apenas maiúsculas, retorna 0
    assert count_upper('aeiou') == 0


def test_c11_r1():
    # [R1/normal] Mistura: vogais maiúsculas em pares 'O' (0) e 'U' (4) contam, 'A' em índice 1 não conta, retorna 2
    assert count_upper('OAbcU') == 2
