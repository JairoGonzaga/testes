"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef098_count_upper."""

import math

import pytest

from alvo import count_upper


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: vogal maiúscula em índice par (E em índice 4)
    r = count_upper('aBCdEf')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: string sem letras maiúsculas retorna 0
    r = count_upper('abcdefg')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: B em índice 1 (ímpar) e E em índice 3 (ímpar) não contam, retorna 0
    r = count_upper('dBBE')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/fronteira] String vazia: nenhum índice, retorna 0
    r = count_upper('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/fronteira] Um único caractere 'A' no índice 0 (par): conta como 1
    r = count_upper('A')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/fronteira] Um único caractere 'B' no índice 0 (par), consoante: retorna 0
    r = count_upper('B')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/normal] Todas as vogais maiúsculas em posições pares: A(0), E(2), I(4), O(6), U(8) conta 5
    r = count_upper('AxExIxOxU')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/normal] Todas as vogais maiúsculas em posições ímpares: retorna 0
    r = count_upper('xAxExIx')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Vogais minúsculas em posições pares não contam, retorna 0
    r = count_upper('aeiou')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Consoantes maiúsculas em posições pares não contam, retorna 0
    r = count_upper('BCDFG')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/fronteira] Vogal maiúscula no último índice par de string de tamanho ímpar (índice 2 de 'ABC'): conta 1
    r = count_upper('ABC')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] Vogal maiúscula apenas no último índice ímpar ('ZAZ' não; 'ZZA' índice 2 par conta; 'ZAZA' idx1 e idx3 não contam): retorna 0
    r = count_upper('ZAZA')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] Vogal maiúscula no índice 1 (primeiro ímpar) com vogal maiúscula no índice 0 e no 2: conta 2
    r = count_upper('EAE')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/normal] Mistura de vogais maiúsculas pares e ímpares com consoantes: 'UaIbO' -> U(0), I(2), O(4) conta 3
    r = count_upper('UaIbO')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c15_r1():
    # [R1/normal] Caracteres não alfabéticos em índices pares não atrapalham a contagem: 'A1E2I' conta 3
    r = count_upper('A1E2I')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c16_r1():
    # [R1/normal] Espaços e pontuação em índices pares, vogal maiúscula em índice par no meio: 'A.E E' conta A(0) e E(2) e o E(4) = 3
    r = count_upper('A.E E')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c17_r1():
    # [R1/normal] String apenas com vogal maiúscula única em índice par no fim de string longa
    r = count_upper('bcdfghjkO')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/normal] Vogal maiúscula acentuada (fora de A,E,I,O,U) não é vogal da lista, retorna 0
    r = count_upper('Á')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/normal] Apenas o índice 0 é vogal maiúscula válida em string de tamanho 2, 'AB' conta 1
    r = count_upper('AB')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/normal] Alternância de maiúsculas vogais em todos os índices pares de string longa de 10 caracteres
    r = count_upper('AEIOUAEIOU')
    assert type(r).__name__ == 'int'
    assert r == 5
