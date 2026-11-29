"""Testes gerados pela condição B (agente) para hef103_rounded_avg."""

import math

import pytest

from alvo import rounded_avg


def test_c1_r1():
    # [R1/normal] Média de 1..5 é 3, binário '0b11'
    assert rounded_avg(1, 5) == '0b11'


def test_c2_r1():
    # [R1/normal] Média de 10..20 é 15, binário '0b1111'
    assert rounded_avg(10, 20) == '0b1111'


def test_c3_r1():
    # [R1/normal] Média de 20..33 é 26,5, arredondada para 26 (arredondamento para par), binário '0b11010'
    assert rounded_avg(20, 33) == '0b11010'


def test_c4_r1():
    # [R1/fronteira] Intervalo de um único elemento: média é o próprio n, binário de n
    assert rounded_avg(1, 1) == '0b1'


def test_c5_r1():
    # [R1/fronteira] Intervalo de um único elemento com valor maior que 1
    assert rounded_avg(7, 7) == '0b111'


def test_c6_r1():
    # [R1/normal] Média de 1..2 é 1,5, arredondada para 2 (arredondamento para par), binário '0b10'
    assert rounded_avg(1, 2) == '0b10'


def test_c7_r1():
    # [R1/normal] Média de 1..4 é 2,5, arredondada para 2 (arredondamento para par), binário '0b10'
    assert rounded_avg(1, 4) == '0b10'


def test_c8_r1():
    # [R1/fronteira] Intervalo de dois elementos consecutivos com média inteira
    assert rounded_avg(5, 6) == '0b1011'


def test_c9_r1():
    # [R1/normal] Intervalo com média inteira grande: 100..200 média 150, binário '0b10010110'
    assert rounded_avg(100, 200) == '0b10010110'


def test_c10_r1():
    # [R1/invalida] Quando n é maior que m, deve retornar -1
    assert rounded_avg(7, 5) == -1


def test_c11_r1():
    # [R1/fronteira] n exatamente um a mais que m: n é maior que m, retorna -1
    assert rounded_avg(6, 5) == -1


def test_c12_r1():
    # [R1/fronteira] n igual a m não é n maior que m: deve calcular normalmente
    assert rounded_avg(5, 5) == '0b101'
