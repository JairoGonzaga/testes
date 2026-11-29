"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef098_count_upper."""

import math

import pytest

from alvo import count_upper


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'aBCdEf' tem 'E' maiúsculo no índice 4 (par), resultado 1
    r = count_upper('aBCdEf')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: string toda minúscula, resultado 0
    r = count_upper('abcdefg')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'dBBE' tem 'E' maiúsculo no índice 3 (ímpar), resultado 0
    r = count_upper('dBBE')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] String vazia não possui índices, resultado 0
    r = count_upper('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Única vogal maiúscula no índice 0 (par), resultado 1
    r = count_upper('A')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/fronteira] Única vogal maiúscula no índice 1 (ímpar), resultado 0
    r = count_upper('xA')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/normal] Consoante maiúscula no índice par não conta, resultado 0
    r = count_upper('B')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Vogal minúscula no índice par não conta, resultado 0
    r = count_upper('a')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Todas as vogais maiúsculas em índices pares: 'AEIOU' índices 0,2,4 são A,I,U, resultado 3
    r = count_upper('AEIOU')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c10_r1():
    # [R1/normal] Vogais maiúsculas apenas em índices ímpares, resultado 0
    r = count_upper('BEIO')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] Vogal maiúscula no último índice par de string de tamanho ímpar, resultado 1
    r = count_upper('bcEd')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] Vogal maiúscula no último índice ímpar de string de tamanho par, resultado 0
    r = count_upper('abcdEf')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/normal] Mistura de vogais maiúsculas pares e ímpares: 'UaOe' índices 0 (U) e 2 (O) contam, resultado 2
    r = count_upper('UaOe')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/normal] String apenas com consoantes maiúsculas, resultado 0
    r = count_upper('BCDFG')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/normal] Espaços e símbolos nos índices pares não afetam a contagem; 'A' no índice 2 conta, resultado 1
    r = count_upper(' !A')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/normal] Dígitos ocupando posições não geram contagem; vogal maiúscula em índice par, resultado 1
    r = count_upper('1A23')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] Vogal maiúscula com acento não é vogal ASCII; apenas 'E' no índice 0 conta, resultado 1
    r = count_upper('EÉ')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/normal] Vogais maiúsculas repetidas em todas as posições pares de string longa curta: 'AXAXAX' índices 0,2,4 são A, resultado 3
    r = count_upper('AXAXAX')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c19_r1():
    # [R1/fronteira] Entrada de um único caractere minúsculo consoante, resultado 0
    r = count_upper('z')
    assert type(r).__name__ == 'int'
    assert r == 0
