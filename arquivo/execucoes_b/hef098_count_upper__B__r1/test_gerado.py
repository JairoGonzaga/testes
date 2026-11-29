"""Testes gerados pela condição B (agente) para hef098_count_upper."""

import math

import pytest

from alvo import count_upper


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'aBCdEf' tem a vogal maiúscula 'E' no índice 4 (par), retorna 1
    assert count_upper('aBCdEf') == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: string sem letras maiúsculas retorna 0
    assert count_upper('abcdefg') == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'dBBE' tem 'E' no índice 3 (ímpar), e 'B' não é vogal, retorna 0
    assert count_upper('dBBE') == 0


def test_c4_r1():
    # [R1/normal] Vogal maiúscula 'A' no índice 0 (par) é contada
    assert count_upper('A') == 1


def test_c5_r1():
    # [R1/normal] Vogal maiúscula em índice ímpar não é contada: 'BA' tem 'A' no índice 1
    assert count_upper('BA') == 0


def test_c6_r1():
    # [R1/normal] Todas as vogais maiúsculas em índices pares são contadas: 'AEIOU' tem vogais nos índices 0,1,2,3,4, apenas pares 0,2,4 contam
    assert count_upper('AEIOU') == 3


def test_c7_r1():
    # [R1/normal] Consoantes maiúsculas em índices pares não são contadas: 'BCDFG' retorna 0
    assert count_upper('BCDFG') == 0


def test_c8_r1():
    # [R1/normal] Vogais minúsculas em índices pares não são contadas, apenas maiúsculas: 'aeiou' retorna 0
    assert count_upper('aeiou') == 0


def test_c9_r1():
    # [R1/fronteira] String vazia não possui índices nem vogais, retorna 0
    assert count_upper('') == 0


def test_c10_r1():
    # [R1/fronteira] Única vogal maiúscula em índice ímpar (1) de string de tamanho 2 não é contada
    assert count_upper('aE') == 0


def test_c11_r1():
    # [R1/fronteira] Vogal maiúscula no último índice par de string com comprimento ímpar é contada: 'bcdE' tem 'E' no índice 3 (ímpar, não conta); 'bcdEa' tem 'E' no índice 3 e 'a' no 4; usando 'bEcdE' com 'E' nos índice
    assert count_upper('bEcdE') == 1


def test_c12_r1():
    # [R1/normal] Mistura de vogais maiúsculas e minúsculas, apenas maiúsculas em índices pares contam: 'AbEiOu' -> índices pares 0 'A'(conta), 2 'E'(conta), 4 'O'(conta), retorna 3
    assert count_upper('AbEiOu') == 3


def test_c13_r1():
    # [R1/normal] Caracteres não alfabéticos em índices pares não geram contagem: '1 2 3' retorna 0
    assert count_upper('1 2 3') == 0
