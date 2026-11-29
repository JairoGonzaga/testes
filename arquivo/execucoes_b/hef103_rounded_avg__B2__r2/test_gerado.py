"""Testes gerados pela condição B2 (agente v2) para hef103_rounded_avg."""

import math

import pytest

from alvo import rounded_avg


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: média de 1 a 5 é 3, binário 0b11
    assert rounded_avg(1, 5) == '0b11'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: média de 10 a 20 é 15, binário 0b1111
    assert rounded_avg(10, 20) == '0b1111'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: média de 20 a 33 é 26.5, arredonda para 27 (0b11011)? Ver nota: 26.5 arredonda para 26 (arredondamento para par), binário 0b11010
    assert rounded_avg(20, 33) == '0b11010'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: n maior que m retorna -1
    assert rounded_avg(7, 5) == -1


def test_c5_r1():
    # [R1/normal] n igual a m: média é o próprio valor, 5 em binário
    assert rounded_avg(5, 5) == '0b101'


def test_c6_r1():
    # [R1/normal] n igual a m com valor 1
    assert rounded_avg(1, 1) == '0b1'


def test_c7_r1():
    # [R1/normal] Intervalo de 1 a 2: média 1.5, arredondamento para par gives 2, binário 0b10
    assert rounded_avg(1, 2) == '0b10'


def test_c8_r1():
    # [R1/normal] Intervalo de 1 a 3: média exata 2, binário 0b10
    assert rounded_avg(1, 3) == '0b10'


def test_c9_r1():
    # [R1/normal] Intervalo de 1 a 4: média 2.5, arredondamento para par gives 2, binário 0b10
    assert rounded_avg(1, 4) == '0b10'


def test_c10_r1():
    # [R1/normal] Intervalo de 1 a 6: média 3.5, arredonda para 4, binário 0b100
    assert rounded_avg(1, 6) == '0b100'


def test_c11_r1():
    # [R1/normal] Intervalo de 2 a 4: média exata 3, binário 0b11
    assert rounded_avg(2, 4) == '0b11'


def test_c12_r1():
    # [R1/normal] Intervalo de 100 a 200: média exata 150, binário 0b10010110
    assert rounded_avg(100, 200) == '0b10010110'


def test_c13_r1():
    # [R1/normal] Intervalo de 1 a 1000: média exata 500.5 arredonda para par 500, binário 0b111110100
    assert rounded_avg(1, 1000) == '0b111110100'


def test_c14_r1():
    # [R1/normal] Intervalo de 3 a 9: média exata 6, binário 0b110
    assert rounded_avg(3, 9) == '0b110'


def test_c15_r1():
    # [R1/normal] Intervalo de 7 a 13: média exata 10, binário 0b1010
    assert rounded_avg(7, 13) == '0b1010'


def test_c16_r1():
    # [R1/fronteira] Limite n = m - 1, média de dois inteiros consecutivos 10 e 11 é 10.5, arredonda para par 10, binário 0b1010
    assert rounded_avg(10, 11) == '0b1010'


def test_c17_r1():
    # [R1/fronteira] Limite n = m + 1 é inválido pela R1: retorna -1
    assert rounded_avg(11, 10) == -1


def test_c18_r1():
    # [R1/fronteira] Limite de n igual a m com valor grande, 1000 em binário
    assert rounded_avg(1000, 1000) == '0b1111101000'


def test_c19_r1():
    # [R1/invalida] n muito maior que m retorna -1
    assert rounded_avg(100, 1) == -1


def test_c20_r1():
    # [R1/invalida] n maior que m por um único valor retorna -1
    assert rounded_avg(6, 5) == -1
