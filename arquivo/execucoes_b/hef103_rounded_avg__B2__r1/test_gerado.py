"""Testes gerados pela condição B2 (agente v2) para hef103_rounded_avg."""

import math

import pytest

from alvo import rounded_avg


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: média de 1..5 é 3, binário '0b11'
    assert rounded_avg(1, 5) == '0b11'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 7 > 5 retorna -1
    assert rounded_avg(7, 5) == -1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: média de 10..20 é 15, binário '0b1111'
    assert rounded_avg(10, 20) == '0b1111'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: média de 20..33 é 26.5, arredonda para 26 (0b11010)
    assert rounded_avg(20, 33) == '0b11010'


def test_c5_r1():
    # [R1/normal] Mesmo valor: n == m retorna a média igual ao próprio número em binário
    assert rounded_avg(5, 5) == '0b101'


def test_c6_r1():
    # [R1/normal] n == m == 1 retorna '0b1'
    assert rounded_avg(1, 1) == '0b1'


def test_c7_r1():
    # [R1/normal] Média de 1..2 é 1.5, arredonda para 2 ('0b10')
    assert rounded_avg(1, 2) == '0b10'


def test_c8_r1():
    # [R1/normal] Média de 1..4 é 2.5, arredonda (half-even) para 2 ('0b10')
    assert rounded_avg(1, 4) == '0b10'


def test_c9_r1():
    # [R1/normal] Média de 1..3 é 2 exato, '0b10'
    assert rounded_avg(1, 3) == '0b10'


def test_c10_r1():
    # [R1/normal] Média de 2..4 é 3 exato, '0b11'
    assert rounded_avg(2, 4) == '0b11'


def test_c11_r1():
    # [R1/normal] Média de 100..200 é 150, '0b10010110'
    assert rounded_avg(100, 200) == '0b10010110'


def test_c12_r1():
    # [R1/normal] Média de 1..100 é 50.5, arredonda (half-even) para 50 ('0b110010')
    assert rounded_avg(1, 100) == '0b110010'


def test_c13_r1():
    # [R1/normal] Média de 3..6 é 4.5, arredonda (half-even) para 4 ('0b100')
    assert rounded_avg(3, 6) == '0b100'


def test_c14_r1():
    # [R1/normal] Média de 4..7 é 5.5, arredonda (half-even) para 6 ('0b110')
    assert rounded_avg(4, 7) == '0b110'


def test_c15_r1():
    # [R1/normal] Média de 1000..1000 é 1000, binário '0b1111101000'
    assert rounded_avg(1000, 1000) == '0b1111101000'


def test_c16_r1():
    # [R1/normal] Média de 1..1000 é 500.5, arredonda (half-even) para 500 ('0b111110100')
    assert rounded_avg(1, 1000) == '0b111110100'


def test_c17_r1():
    # [R1/fronteira] Fronteira n == m (menor intervalo válido), com n=2
    assert rounded_avg(2, 2) == '0b10'


def test_c18_r1():
    # [R1/fronteira] Fronteira n = m - 1 com média inteira (intervalo de 2 valores ímpares) 9..10 -> 9.5 arredonda para 10 ('0b1010')
    assert rounded_avg(9, 10) == '0b1010'


def test_c19_r1():
    # [R1/fronteira] Fronteira: n exatamente um a mais que m retorna -1
    assert rounded_avg(6, 5) == -1


def test_c20_r1():
    # [R1/fronteira] Fronteira: n igual a m NÃO retorna -1 (não é maior)
    assert rounded_avg(5, 5) == '0b101'


def test_c21_r1():
    # [R1/normal] n muito maior que m retorna -1
    assert rounded_avg(100, 1) == -1


def test_c22_r1():
    # [R1/normal] n maior que m com intervalo grande invertido retorna -1
    assert rounded_avg(33, 20) == -1


def test_c23_r1():
    # [R1/normal] n = 10, m = 9 retorna -1
    assert rounded_avg(10, 9) == -1
