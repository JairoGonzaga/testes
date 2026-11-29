"""Testes gerados pela condição B2 (agente v2) para hef098_count_upper."""

import math

import pytest

from alvo import count_upper


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'E' no índice 4 (par) é vogal maiúscula; 'B' no índice 1 é ímpar e consoante
    assert count_upper('aBCdEf') == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: nenhuma maiúscula em índice par
    assert count_upper('abcdefg') == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'B' e 'B' em índices ímpares e 'E' em índice 3 (ímpar) não contam
    assert count_upper('dBBE') == 0


def test_c4_r1():
    # [R1/normal] String vazia não tem índices, logo zero
    assert count_upper('') == 0


def test_c5_r1():
    # [R1/normal] Um único caractere 'A' no índice 0 (par) é vogal maiúscula
    assert count_upper('A') == 1


def test_c6_r1():
    # [R1/normal] Um único caractere 'B' no índice 0 (par) é consoante, logo zero
    assert count_upper('B') == 0


def test_c7_r1():
    # [R1/normal] Um único caractere 'a' minúscula no índice 0 não conta
    assert count_upper('a') == 0


def test_c8_r1():
    # [R1/normal] Todas as vogais maiúsculas em índices pares: A(0), E(2), I(4), O(6), U(8) somam 5
    assert count_upper('AxExIxOxUx') == 5


def test_c9_r1():
    # [R1/normal] Vogais maiúsculas apenas em índices ímpares não contam: E(1), I(3), O(5), U(7)
    assert count_upper('xExIxOxU') == 0


def test_c10_r1():
    # [R1/normal] Vogais maiúsculas em índices pares e ímpares misturados: 'A' em 0 e 'E' em 1 -> só o 'A' conta
    assert count_upper('AE') == 1


def test_c11_r1():
    # [R1/normal] Vogais maiúsculas consecutivas: 'AEIOU' tem A(0), I(2), U(4) pares -> 3
    assert count_upper('AEIOU') == 3


def test_c12_r1():
    # [R1/normal] Somente consoantes maiúsculas em todas as posições: nenhuma vogal, zero
    assert count_upper('BCDFGHJK') == 0


def test_c13_r1():
    # [R1/normal] Vogais maiúsculas em posições pares com consoantes minúsculas intercaladas: A(0) e O(4) -> 2
    assert count_upper('AbcOdef') == 2


def test_c14_r1():
    # [R1/normal] Mistura de maiúsculas e minúsculas: 'a' minúscula em 0 não conta, 'E' maiúscula em 2 conta -> 1
    assert count_upper('aBEd') == 1


def test_c15_r1():
    # [R1/normal] Caracteres não alfabéticos em índices pares não contam como vogal; 'U' em índice 4 conta -> 1
    assert count_upper('1 2 3U') == 1


def test_c16_r1():
    # [R1/normal] Espaços e dígitos ocupando índices pares não atrapalham a contagem; 'O' em índice 2 conta -> 1
    assert count_upper('1 O 9') == 1


def test_c17_r1():
    # [R1/fronteira] Limite de índice: vogal maiúscula no último índice par de uma string de tamanho ímpar ('xyA', índice 2 é par)
    assert count_upper('xyA') == 1


def test_c18_r1():
    # [R1/fronteira] Limite de índice: vogal maiúscula no último índice ímpar de uma string de tamanho par ('xE', índice 1 é ímpar) não conta
    assert count_upper('xE') == 0


def test_c19_r1():
    # [R1/fronteira] Limite inferior: vogal maiúscula exatamente no índice 0 conta
    assert count_upper('Ebbbb') == 1


def test_c20_r1():
    # [R1/fronteira] Limite inferior: vogal maiúscula no índice 1 (primeiro ímpar) não conta
    assert count_upper('bObbb') == 0


def test_c21_r1():
    # [R1/normal] String longa com vogais maiúsculas em todos os índices pares até o fim: 10 pares
    assert count_upper('AxAxAxAxAxAxAxAxAxAx') == 10


def test_c22_r1():
    # [R1/normal] Consoante maiúscula 'Y' em índice par não é vogal; zero
    assert count_upper('Yabc') == 0


def test_c23_r1():
    # [R1/normal] Todas as vogais maiúsculas em posições ímpares: nenhuma conta, zero
    assert count_upper('xAxExIxOxU') == 0


def test_c24_r1():
    # [R1/invalida] Entrada não-string (inteiro) não é tratada pela regra; deve levantar exceção
    with pytest.raises(TypeError):
        count_upper(123)
