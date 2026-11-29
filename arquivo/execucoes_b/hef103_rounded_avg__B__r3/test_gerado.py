"""Testes gerados pela condição B (agente) para hef103_rounded_avg."""

import math

import pytest

from alvo import rounded_avg


def test_c1_r1():
    # [R1/normal] Média de 1 a 5 é 3, binário '0b11'
    assert rounded_avg(1, 5) == '0b11'


def test_c2_r1():
    # [R1/normal] Média de 10 a 20 é 15, binário '0b1111'
    assert rounded_avg(10, 20) == '0b1111'


def test_c3_r1():
    # [R1/normal] Média de 20 a 33 é 26,5, arredondada para 26 (arredondamento para par), binário '0b11010'
    assert rounded_avg(20, 33) == '0b11010'


def test_c4_r1():
    # [R1/fronteira] Quando n é igual a m, a média é o próprio valor
    assert rounded_avg(7, 7) == '0b111'


def test_c5_r1():
    # [R1/fronteira] Intervalo de dois valores consecutivos: média 1,5 arredondada para 2, binário '0b10'
    assert rounded_avg(1, 2) == '0b10'


def test_c6_r1():
    # [R1/fronteira] Menor entrada possível positiva com n igual a m igual a 1, binário '0b1'
    assert rounded_avg(1, 1) == '0b1'


def test_c7_r1():
    # [R1/normal] Intervalo de três valores, média igual ao valor central 2, binário '0b10'
    assert rounded_avg(1, 3) == '0b10'


def test_c8_r1():
    # [R1/invalida] Quando n é maior que m, deve retornar -1
    assert rounded_avg(7, 5) == -1


def test_c9_r1():
    # [R1/fronteira] n maior que m por apenas uma unidade deve retornar -1
    assert rounded_avg(5, 4) == -1
