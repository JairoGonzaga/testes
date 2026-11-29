"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef103_rounded_avg."""

import math

import pytest

from alvo import rounded_avg


def test_c1_r1():
    # [R1/normal] Média de 1..5 é 3, binário '0b11'
    r = rounded_avg(1, 5)
    assert type(r).__name__ == 'str'
    assert r == '0b11'


def test_c2_r1():
    # [R1/normal] Média de 10..20 é 15, binário '0b1111'
    r = rounded_avg(10, 20)
    assert type(r).__name__ == 'str'
    assert r == '0b1111'


def test_c3_r1():
    # [R1/normal] Média de 20..33 é 26.5, arredondada para 26 ou 27, binário '0b11010' ou '0b11011' conforme arredondamento
    r = rounded_avg(20, 33)
    assert type(r).__name__ == 'str'
    assert r == '0b11010'


def test_c4_r1():
    # [R1/normal] Intervalo de um único inteiro n==m: média é o próprio número
    r = rounded_avg(7, 7)
    assert type(r).__name__ == 'str'
    assert r == '0b111'


def test_c5_r1():
    # [R1/normal] Intervalo pequeno 1..2: média 1.5 arredondada, binário correspondente
    r = rounded_avg(1, 2)
    assert type(r).__name__ == 'str'
    assert r == '0b10'


def test_c6_r1():
    # [R1/normal] Intervalo 2..4: média 3, binário '0b11'
    r = rounded_avg(2, 4)
    assert type(r).__name__ == 'str'
    assert r == '0b11'


def test_c7_r1():
    # [R1/normal] Intervalo 3..6: média 4.5, arredondamento de meio, binário correspondente
    r = rounded_avg(3, 6)
    assert type(r).__name__ == 'str'
    assert r == '0b100'


def test_c8_r1():
    # [R1/normal] Intervalo 1..10: média 5.5, arredondamento de meio, binário correspondente
    r = rounded_avg(1, 10)
    assert type(r).__name__ == 'str'
    assert r == '0b110'


def test_c9_r1():
    # [R1/normal] Intervalo 4..8: média 6, binário '0b110'
    r = rounded_avg(4, 8)
    assert type(r).__name__ == 'str'
    assert r == '0b110'


def test_c10_r1():
    # [R1/normal] Intervalo 5..9: média 7, binário '0b111'
    r = rounded_avg(5, 9)
    assert type(r).__name__ == 'str'
    assert r == '0b111'


def test_c11_r1():
    # [R1/normal] Passagem por kwargs com n e m nomeados
    r = rounded_avg(n=1, m=5)
    assert type(r).__name__ == 'str'
    assert r == '0b11'


def test_c12_r1():
    # [R1/normal] Intervalo 12..15: média 13.5, arredondamento de meio, binário correspondente
    r = rounded_avg(12, 15)
    assert type(r).__name__ == 'str'
    assert r == '0b1110'


def test_c13_r1():
    # [R1/normal] Intervalo 1..3: média 2, binário '0b10'
    r = rounded_avg(1, 3)
    assert type(r).__name__ == 'str'
    assert r == '0b10'


def test_c14_r1():
    # [R1/normal] Intervalo 6..6 com n==m com valor maior, média é o próprio número, binário '0b110'
    r = rounded_avg(6, 6)
    assert type(r).__name__ == 'str'
    assert r == '0b110'


def test_c15_r1():
    # [R1/normal] Intervalo 2..9: média 5.5, arredondamento de meio, binário correspondente
    r = rounded_avg(2, 9)
    assert type(r).__name__ == 'str'
    assert r == '0b110'


def test_c16_r1():
    # [R1/invalida] n maior que m: deve retornar -1
    r = rounded_avg(7, 5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c17_r1():
    # [R1/invalida] n maior que m por apenas 1: deve retornar -1
    r = rounded_avg(4, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c18_r1():
    # [R1/invalida] n muito maior que m: deve retornar -1
    r = rounded_avg(20, 2)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c19_r1():
    # [R1/fronteira] n igual a m: não é inválido, retorna representação binária do próprio valor (limite inferior da condição de inversão)
    r = rounded_avg(5, 5)
    assert type(r).__name__ == 'str'
    assert r == '0b101'


def test_c20_r1():
    # [R1/fronteira] n exatamente um menor que m: não é inválido, retorna binário da média (limite da condição de inversão)
    r = rounded_avg(4, 5)
    assert type(r).__name__ == 'str'
    assert r == '0b100'


def test_c21_r1():
    # [R1/fronteira] n igual a m com valor 1: limite inferior de inteiros positivos
    r = rounded_avg(1, 1)
    assert type(r).__name__ == 'str'
    assert r == '0b1'


def test_c23_r1():
    # [R1/invalida] n=2 e m=1: n maior que m por um, retorna -1
    r = rounded_avg(2, 1)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c24_r1():
    # [R1/invalida] n=10 e m=9: n maior que m por um, retorna -1
    r = rounded_avg(10, 9)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c25_r1():
    # [R1/invalida] n=15 e m=12 passados por kwargs, retorna -1
    r = rounded_avg(n=15, m=12)
    assert type(r).__name__ == 'int'
    assert r == -1
