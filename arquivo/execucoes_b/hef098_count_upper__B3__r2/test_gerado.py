"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef098_count_upper."""

import math

import pytest

from alvo import count_upper


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: uma vogal maiúscula em índice par ('E' no índice 4)
    r = count_upper('aBCdEf')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: string sem nenhuma letra maiúscula retorna 0
    r = count_upper('abcdefg')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: vogal maiúscula 'E' em índice ímpar não conta
    r = count_upper('dBBE')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] String vazia não possui vogais maiúsculas em índices pares
    r = count_upper('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/fronteira] Única letra 'A' no índice 0 (menor índice par) deve contar
    r = count_upper('A')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/fronteira] Única letra 'A' no índice 1 (primeiro índice ímpar) não deve contar
    r = count_upper('aA')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/fronteira] Única letra 'B' (consoante maiúscula) no índice 0 não deve contar
    r = count_upper('B')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Todas as vogais maiúsculas em índices pares: 'AEIOU' tem 3 em índices pares (0, 2, 4)
    r = count_upper('AEIOU')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c9_r1():
    # [R1/normal] Vogais maiúsculas apenas em índices ímpares retornam 0
    r = count_upper('aEiO')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Vogais minúsculas em índices pares não devem contar
    r = count_upper('aeiou')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Mistura: 'U' no índice 0 e 'A' no índice 2 contam; 'E' no índice 1 não
    r = count_upper('UEAbc')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c12_r1():
    # [R1/normal] Somente consoantes maiúsculas em índices pares: resultado 0
    r = count_upper('BCDFG')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] Vogal maiúscula no último índice par de uma string de tamanho ímpar
    r = count_upper('bcdeA')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/fronteira] Vogal maiúscula no último índice ímpar de string de tamanho par não conta
    r = count_upper('bcdE')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/normal] Caracteres não alfabéticos (dígitos e símbolos) em índices pares não afetam a contagem de vogais
    r = count_upper('1A2E3!')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/normal] Espaços em índices pares sem vogais maiúsculas retornam 0
    r = count_upper(' A B ')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] Todas as vogais maiúsculas em posições pares com repetição: 'AAAA' conta 2 (índices 0 e 2)
    r = count_upper('AAAA')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/normal] String de tamanho 2 com vogal maiúscula apenas no índice 1 retorna 0
    r = count_upper('aO')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/normal] String longa alternada: vogais maiúsculas nos índices pares 0, 2, 4 contam 3
    r = count_upper('AbEdIf')
    assert type(r).__name__ == 'int'
    assert r == 3
