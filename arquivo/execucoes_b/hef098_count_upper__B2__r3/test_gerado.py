"""Testes gerados pela condição B2 (agente v2) para hef098_count_upper."""

import math

import pytest

from alvo import count_upper


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'aBCdEf' tem vogal maiúscula 'E' no índice 4 (par) -> 1
    assert count_upper('aBCdEf') == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'abcdefg' sem vogais maiúsculas -> 0
    assert count_upper('abcdefg') == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'dBBE' tem 'E' maiúsculo no índice 3 (ímpar), não conta -> 0
    assert count_upper('dBBE') == 0


def test_c4_r1():
    # [R1/normal] String vazia não possui vogais maiúsculas -> 0
    assert count_upper('') == 0


def test_c5_r1():
    # [R1/normal] Apenas 'A' maiúsculo no índice 0 (par) -> 1
    assert count_upper('A') == 1


def test_c6_r1():
    # [R1/normal] Apenas 'E' maiúsculo no índice 0 (par) -> 1
    assert count_upper('E') == 1


def test_c7_r1():
    # [R1/normal] Apenas 'I' maiúsculo no índice 0 (par) -> 1
    assert count_upper('I') == 1


def test_c8_r1():
    # [R1/normal] Apenas 'O' maiúsculo no índice 0 (par) -> 1
    assert count_upper('O') == 1


def test_c9_r1():
    # [R1/normal] Apenas 'U' maiúsculo no índice 0 (par) -> 1
    assert count_upper('U') == 1


def test_c10_r1():
    # [R1/normal] Consoante maiúscula em índice par não conta -> 0
    assert count_upper('B') == 0


def test_c11_r1():
    # [R1/normal] Vogal minúscula em índice par não conta -> 0
    assert count_upper('a') == 0


def test_c12_r1():
    # [R1/normal] Vogal maiúscula apenas em índice ímpar não conta -> 0
    assert count_upper('bA') == 0


def test_c13_r1():
    # [R1/normal] 'AEIOU' todas em índices pares (0,2,4) -> 3
    assert count_upper('AxEyI') == 3


def test_c14_r1():
    # [R1/normal] 'UUUU' com vogais em índices 0 e 2 (pares) e 1 e 3 (ímpares): conta apenas 0 e 2 -> 2
    assert count_upper('UUUU') == 2


def test_c15_r1():
    # [R1/normal] Vogais maiúsculas em todos os índices pares de string longa -> contagem dos pares
    assert count_upper('AbEcIdOfUg') == 5


def test_c16_r1():
    # [R1/normal] Mistura: pares com vogais maiúsculas em 0 e 4, ímpar com vogal maiúscula em 1 -> 2
    assert count_upper('AEzzOxx') == 2


def test_c17_r1():
    # [R1/normal] Sem nenhuma vogal maiúscula, apenas minúsculas em posições pares e ímpares -> 0
    assert count_upper('aeiouaeiou') == 0


def test_c18_r1():
    # [R1/normal] Somente caracteres não alfabéticos -> 0
    assert count_upper('1234 !@#') == 0


def test_c19_r1():
    # [R1/fronteira] Índice 0 é par: vogal maiúscula na primeira posição conta
    assert count_upper('Ab') == 1


def test_c20_r1():
    # [R1/fronteira] Índice 1 é ímpar: vogal maiúscula na segunda posição não conta
    assert count_upper('aE') == 0


def test_c21_r1():
    # [R1/fronteira] Último índice par em string de tamanho ímpar (índice 2) conta
    assert count_upper('abU') == 1


def test_c22_r1():
    # [R1/fronteira] Último índice ímpar em string de tamanho par (índice 3) não conta
    assert count_upper('abcO') == 0


def test_c23_r1():
    # [R1/fronteira] String de um caractere consoante maiúscula -> 0
    assert count_upper('Z') == 0


def test_c24_r1():
    # [R1/normal] Vogal acentuada maiúscula não é vogal da lista A,E,I,O,U -> 0
    assert count_upper('Á') == 0
