"""Testes gerados pela condição B2 (agente v2) para hef103_rounded_avg."""

import math

import pytest

from alvo import rounded_avg


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: média de 1..5 é 3, binário '0b11'
    assert rounded_avg(1, 5) == '0b11'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: n maior que m retorna -1
    assert rounded_avg(7, 5) == -1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: média de 10..20 é 15, binário '0b1111'
    assert rounded_avg(10, 20) == '0b1111'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: média de 20..33 é 26,5, arredondada para 26 (par), binário '0b11010'
    assert rounded_avg(20, 33) == '0b11010'


def test_c5_r1():
    # [R1/normal] Intervalo de um único elemento: n igual a m, média é o próprio valor
    assert rounded_avg(5, 5) == '0b101'


def test_c6_r1():
    # [R1/normal] n igual a m igual a 1: média 1, binário '0b1'
    assert rounded_avg(1, 1) == '0b1'


def test_c7_r1():
    # [R1/normal] Intervalo 1..2: média 1,5 arredondada para 2 (arredondamento para par), binário '0b10'
    assert rounded_avg(1, 2) == '0b10'


def test_c8_r1():
    # [R1/normal] Intervalo 1..3: média 2, binário '0b10'
    assert rounded_avg(1, 3) == '0b10'


def test_c9_r1():
    # [R1/normal] Intervalo 1..4: média 2,5 arredondada para 2 (arredondamento para par), binário '0b10'
    assert rounded_avg(1, 4) == '0b10'


def test_c10_r1():
    # [R1/normal] Intervalo 2..3: média 2,5 arredondada para 2, binário '0b10'
    assert rounded_avg(2, 3) == '0b10'


def test_c11_r1():
    # [R1/normal] Intervalo 3..4: média 3,5 arredondada para 4, binário '0b100'
    assert rounded_avg(3, 4) == '0b100'


def test_c12_r1():
    # [R1/normal] Intervalo 1..10: média 5,5 arredondada para 6, binário '0b110'
    assert rounded_avg(1, 10) == '0b110'


def test_c13_r1():
    # [R1/normal] Intervalo 1..100: média 50,5 arredondada para 50, binário '0b110010'
    assert rounded_avg(1, 100) == '0b110010'


def test_c14_r1():
    # [R1/normal] Intervalo 100..200: média 150, binário '0b10010110'
    assert rounded_avg(100, 200) == '0b10010110'


def test_c15_r1():
    # [R1/normal] Intervalo 1..1000: média 500,5 arredondada para 500, binário '0b111110100'
    assert rounded_avg(1, 1000) == '0b111110100'


def test_c16_r1():
    # [R1/normal] Argumentos passados por nome: média de 1..5 é 3, binário '0b11'
    assert rounded_avg(n=1, m=5) == '0b11'


def test_c17_r1():
    # [R1/fronteira] Fronteira n == m com valor mínimo 1, pelo lado de n igual a m
    assert rounded_avg(1, 1) == '0b1'


def test_c18_r1():
    # [R1/fronteira] Fronteira logo acima de n == m: n = m - 1 com média exata 2,5 arredondada, verifica lado n < m
    assert rounded_avg(4, 5) == '0b101'


def test_c19_r1():
    # [R1/fronteira] Fronteira n = m + 1: deve retornar -1 (lado n > m)
    assert rounded_avg(6, 5) == -1


def test_c20_r1():
    # [R1/fronteira] Fronteira n = m + 1 com valores pequenos: n = 2, m = 1
    assert rounded_avg(2, 1) == -1


def test_c21_r1():
    # [R1/fronteira] Arredondamento para cima com metade exata ímpar: média 3,5 arredonda para 4
    assert rounded_avg(3, 4) == '0b100'


def test_c22_r1():
    # [R1/fronteira] Arredondamento para baixo com metade exata par: média 2,5 arredonda para 2
    assert rounded_avg(2, 3) == '0b10'


def test_c23_r1():
    # [R1/invalida] Caso n maior que m com valores grandes: retorna -1
    assert rounded_avg(100, 50) == -1


def test_c24_r1():
    # [R1/invalida] Caso n maior que m com diferença de um: retorna -1
    assert rounded_avg(33, 32) == -1
