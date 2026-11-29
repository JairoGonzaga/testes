"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef103_rounded_avg."""

import math

import pytest

from alvo import rounded_avg


def test_c1_r1():
    # [R1/normal] Média de 1 a 5 é 3, binário '0b11'
    r = rounded_avg(1, 5)
    assert type(r).__name__ == 'str'
    assert r == '0b11'


def test_c2_r1():
    # [R1/normal] Média de 10 a 20 é 15, binário '0b1111'
    r = rounded_avg(10, 20)
    assert type(r).__name__ == 'str'
    assert r == '0b1111'


def test_c3_r1():
    # [R1/normal] Média de 20 a 33 é 26.5, arredondada para 26 ou 27, binário de 26 '0b11010'
    r = rounded_avg(20, 33)
    assert type(r).__name__ == 'str'
    assert r == '0b11010'


def test_c4_r1():
    # [R1/normal] Intervalo de dois elementos, média 1.5, arredondamento para cima
    r = rounded_avg(1, 2)
    assert type(r).__name__ == 'str'
    assert r == '0b10'


def test_c5_r1():
    # [R1/normal] Intervalo de três elementos, média exata igual ao central
    r = rounded_avg(2, 4)
    assert type(r).__name__ == 'str'
    assert r == '0b11'


def test_c6_r1():
    # [R1/normal] Intervalo pequeno com média 4, binário '0b100'
    r = rounded_avg(3, 5)
    assert type(r).__name__ == 'str'
    assert r == '0b100'


def test_c7_r1():
    # [R1/normal] Intervalo de 1 a 10, média 5.5 arredondada, binário correspondente
    r = rounded_avg(1, 10)
    assert type(r).__name__ == 'str'
    assert r == '0b110'


def test_c8_r1():
    # [R1/normal] Intervalo de 5 a 7, média 6, binário '0b110'
    r = rounded_avg(5, 7)
    assert type(r).__name__ == 'str'
    assert r == '0b110'


def test_c9_r1():
    # [R1/normal] Intervalo de 1 a 3, média 2, binário '0b10'
    r = rounded_avg(1, 3)
    assert type(r).__name__ == 'str'
    assert r == '0b10'


def test_c10_r1():
    # [R1/normal] Intervalo de 2 a 8, média 5, binário '0b101'
    r = rounded_avg(2, 8)
    assert type(r).__name__ == 'str'
    assert r == '0b101'


def test_c11_r1():
    # [R1/fronteira] n igual a m, média é o próprio valor, binário do valor
    r = rounded_avg(5, 5)
    assert type(r).__name__ == 'str'
    assert r == '0b101'


def test_c12_r1():
    # [R1/fronteira] n igual a m igual a 1, binário '0b1'
    r = rounded_avg(1, 1)
    assert type(r).__name__ == 'str'
    assert r == '0b1'


def test_c14_r1():
    # [R1/fronteira] Intervalo 4 a 6 com média exata 5 sem necessidade de arredondamento
    r = rounded_avg(4, 6)
    assert type(r).__name__ == 'str'
    assert r == '0b101'


def test_c15_r1():
    # [R1/fronteira] Intervalo 7 a 8 com média 7.5 arredondada para 8
    r = rounded_avg(7, 8)
    assert type(r).__name__ == 'str'
    assert r == '0b1000'


def test_c16_r1():
    # [R1/fronteira] Intervalo 6 a 7 com média 6.5 arredondada para 7
    r = rounded_avg(6, 7)
    assert type(r).__name__ == 'str'
    assert r == '0b110'


def test_c17_r1():
    # [R1/normal] n maior que m, deve retornar -1
    r = rounded_avg(7, 5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c18_r1():
    # [R1/fronteira] n exatamente um a mais que m, deve retornar -1
    r = rounded_avg(6, 5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c19_r1():
    # [R1/fronteira] n igual a m mais um com valores pequenos, retorna -1
    r = rounded_avg(2, 1)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c20_r1():
    # [R1/normal] n bem maior que m, retorna -1
    r = rounded_avg(20, 10)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c21_r1():
    # [R1/fronteira] n igual a m, não deve retornar -1 (limite da condição n maior que m)
    r = rounded_avg(3, 3)
    assert type(r).__name__ == 'str'
    assert r == '0b11'
