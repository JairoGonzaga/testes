"""Testes gerados pela condição B2 (agente v2) para hef098_count_upper."""

import math

import pytest

from alvo import count_upper


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'aBCdEf' tem vogal maiúscula 'E' no índice 4 (par); 'A' não existe; retorna 1
    assert count_upper('aBCdEf') == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: string sem letras maiúsculas retorna 0
    assert count_upper('abcdefg') == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'dBBE' tem 'E' no índice 3 (ímpar), não conta; retorna 0
    assert count_upper('dBBE') == 0


def test_c4_r1():
    # [R1/normal] String vazia não possui vogais maiúsculas em índices pares; retorna 0
    assert count_upper('') == 0


def test_c5_r1():
    # [R1/normal] Única letra 'A' maiúscula no índice 0 (par); retorna 1
    assert count_upper('A') == 1


def test_c6_r1():
    # [R1/normal] Única letra 'E' maiúscula no índice 0 (par); retorna 1
    assert count_upper('E') == 1


def test_c7_r1():
    # [R1/normal] Única letra maiúscula não vogal 'B' no índice 0; retorna 0
    assert count_upper('B') == 0


def test_c8_r1():
    # [R1/normal] Única vogal minúscula 'a' no índice 0 não conta; retorna 0
    assert count_upper('a') == 0


def test_c9_r1():
    # [R1/normal] Vogais maiúsculas 'A','E','I','O','U' em índices 0,2,4,6,8 (todos pares); retorna 5
    assert count_upper('AxExIxOxU') == 5


def test_c10_r1():
    # [R1/normal] Todas as vogais maiúsculas em posições ímpares; retorna 0
    assert count_upper('xAxExIxOxU') == 0


def test_c11_r1():
    # [R1/normal] Maiúsculas 'I' e 'O' em índices pares e 'E' em ímpar; conta somente as pares; retorna 2
    assert count_upper('IEO') == 2


def test_c12_r1():
    # [R1/normal] Consoantes maiúsculas em índices pares não contam; retorna 0
    assert count_upper('BCDFG') == 0


def test_c13_r1():
    # [R1/normal] Vogal maiúscula 'U' em índice par entre consoantes e minúsculas; retorna 1
    assert count_upper('bcUdf') == 1


def test_c14_r1():
    # [R1/normal] Mistura de vogais maiúsculas em pares e ímpares; conta apenas as de índice par (índices 0 e 4); retorna 2
    assert count_upper('AbEfIgOhE') == 2


def test_c15_r1():
    # [R1/normal] Vogais maiúsculas repetidas em índices pares consecutivos; retorna 3
    assert count_upper('AAAbbb') == 2


def test_c16_r1():
    # [R1/fronteira] Índice 0 é par: vogal maiúscula na primeira posição é contada
    assert count_upper('OBC') == 1


def test_c17_r1():
    # [R1/fronteira] Índice 1 é ímpar: vogal maiúscula na segunda posição não é contada
    assert count_upper('bO') == 0


def test_c18_r1():
    # [R1/fronteira] Última posição com índice par (índice 2 em string de tamanho 3) é contada
    assert count_upper('bcE') == 1


def test_c19_r1():
    # [R1/fronteira] Última posição com índice ímpar (índice 3 em string de tamanho 4) não é contada
    assert count_upper('bcdE') == 0


def test_c20_r1():
    # [R1/normal] Sequência longa de vogais maiúsculas alternadas: pares contam, ímpares não; 'AEIOU' repetido 2 vezes com posições 0..9, pares = índices 0,2,4,6,8 -> A,I,U,E,O ; todas são vogais, retorna 5
    assert count_upper('AEIOUAEIOU') == 5
