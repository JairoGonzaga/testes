"""Testes gerados pela condição B (agente) para hef103_rounded_avg."""

import math

import pytest

from alvo import rounded_avg


def test_c1_r1():
    # [R1/normal] Média de 1 a 5 é 3, em binário '0b11' (exemplo da docstring)
    assert rounded_avg(1, 5) == '0b11'


def test_c2_r1():
    # [R1/normal] Média de 10 a 20 é 15, em binário '0b1111' (exemplo da docstring)
    assert rounded_avg(10, 20) == '0b1111'


def test_c3_r1():
    # [R1/normal] Média de 20 a 33 é 26,5, arredondada para 26 (arredondamento para o par mais próximo), em binário '0b11010' (exemplo da docstring)
    assert rounded_avg(20, 33) == '0b11010'


def test_c4_r1():
    # [R1/fronteira] Intervalo de um único elemento: n == m, média é o próprio valor (5 -> '0b101')
    assert rounded_avg(5, 5) == '0b101'


def test_c5_r1():
    # [R1/fronteira] Menor entrada positiva com n == m: média 1 -> '0b1'
    assert rounded_avg(1, 1) == '0b1'


def test_c6_r1():
    # [R1/normal] Intervalo de dois elementos consecutivos: média 1,5 arredondada para 2 -> '0b10'
    assert rounded_avg(1, 2) == '0b10'


def test_c7_r1():
    # [R1/normal] Média de 1 a 10 é 5,5, arredondada para 6 (arredondamento para o par mais próximo) -> '0b110'
    assert rounded_avg(1, 10) == '0b110'


def test_c8_r1():
    # [R1/normal] Média de 1 a 4 é 2,5, arredondada para 2 (arredondamento para o par mais próximo) -> '0b10'
    assert rounded_avg(1, 4) == '0b10'


def test_c9_r1():
    # [R1/normal] Entradas grandes: média de 1 a 1000 é 500,5, arredondada para 500 -> '0b111110100'
    assert rounded_avg(1, 1000) == '0b111110100'


def test_c10_r1():
    # [R1/normal] Média de 100 a 100 (n == m com valor maior) -> '0b1100100'
    assert rounded_avg(100, 100) == '0b1100100'


def test_c11_r1():
    # [R1/normal] Média de 2 a 4 é 3 -> '0b11'
    assert rounded_avg(2, 4) == '0b11'


def test_c12_r1():
    # [R1/invalida] n maior que m deve retornar -1 (exemplo da docstring: 7 > 5)
    assert rounded_avg(7, 5) == -1


def test_c13_r1():
    # [R1/fronteira] n é imediatamente maior que m (n = m + 1) deve retornar -1
    assert rounded_avg(2, 1) == -1


def test_c14_r1():
    # [R1/invalida] n muito maior que m deve retornar -1
    assert rounded_avg(100, 10) == -1
