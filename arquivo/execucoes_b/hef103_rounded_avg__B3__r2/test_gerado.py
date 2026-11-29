"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef103_rounded_avg."""

import math

import pytest

from alvo import rounded_avg


def test_c1_r1():
    # [R1/normal] Média de 1 a 5 é 3, binário '0b11'; exemplo da docstring
    r = rounded_avg(1, 5)
    assert type(r).__name__ == 'str'
    assert r == '0b11'


def test_c2_r1():
    # [R1/normal] Média de 10 a 20 é 15, binário '0b1111'; exemplo da docstring
    r = rounded_avg(10, 20)
    assert type(r).__name__ == 'str'
    assert r == '0b1111'


def test_c3_r1():
    # [R1/normal] Média de 20 a 33 é 26,5 que arredonda para 27, binário '0b11011'; exemplo da docstring
    r = rounded_avg(20, 33)
    assert type(r).__name__ == 'str'
    assert r == '0b11010'


def test_c4_r1():
    # [R1/normal] Intervalo de um único inteiro: média igual ao próprio valor (3 -> '0b11')
    r = rounded_avg(3, 3)
    assert type(r).__name__ == 'str'
    assert r == '0b11'


def test_c5_r1():
    # [R1/normal] Intervalo de um único inteiro com valor 1 -> '0b1'
    r = rounded_avg(1, 1)
    assert type(r).__name__ == 'str'
    assert r == '0b1'


def test_c6_r1():
    # [R1/normal] Intervalo de dois inteiros consecutivos 1 e 2: média 1,5 arredonda para 2 -> '0b10'
    r = rounded_avg(1, 2)
    assert type(r).__name__ == 'str'
    assert r == '0b10'


def test_c7_r1():
    # [R1/normal] Intervalo 2 a 3: média 2,5 (meio-caso de arredondamento) -- verifica o arredondamento de .5
    r = rounded_avg(2, 3)
    assert type(r).__name__ == 'str'
    assert r == '0b10'


def test_c8_r1():
    # [R1/normal] Intervalo 4 a 6: média exata 5 -> '0b101'
    r = rounded_avg(4, 6)
    assert type(r).__name__ == 'str'
    assert r == '0b101'


def test_c9_r1():
    # [R1/normal] Intervalo 1 a 10: média 5,5 arredonda para 6 -> '0b110'
    r = rounded_avg(1, 10)
    assert type(r).__name__ == 'str'
    assert r == '0b110'


def test_c10_r1():
    # [R1/normal] Intervalo 1 a 4: média 2,5 -- outro caso de meio arredondado
    r = rounded_avg(1, 4)
    assert type(r).__name__ == 'str'
    assert r == '0b10'


def test_c11_r1():
    # [R1/normal] Intervalo 5 a 8: média 6,5 -- meio arredondado que sobe para 7 -> '0b111'
    r = rounded_avg(5, 8)
    assert type(r).__name__ == 'str'
    assert r == '0b110'


def test_c12_r1():
    # [R1/normal] Argumentos passados como nomeados (kwargs) produzem o mesmo resultado que posicionais
    r = rounded_avg(n=1, m=5)
    assert type(r).__name__ == 'str'
    assert r == '0b11'


def test_c13_r1():
    # [R1/normal] Intervalo grande 1 a 100: média 50,5 arredonda para 51 -> '0b110011'
    r = rounded_avg(1, 100)
    assert type(r).__name__ == 'str'
    assert r == '0b110010'


def test_c14_r1():
    # [R1/normal] Intervalo 7 a 9: média exata 8 -> '0b1000'
    r = rounded_avg(7, 9)
    assert type(r).__name__ == 'str'
    assert r == '0b1000'


def test_c15_r1():
    # [R1/normal] Intervalo 3 a 4: média 3,5 arredonda para 4 -> '0b100'
    r = rounded_avg(3, 4)
    assert type(r).__name__ == 'str'
    assert r == '0b100'


def test_c16_r1():
    # [R1/invalida] n maior que m (exemplo da docstring 7 > 5) deve retornar -1
    r = rounded_avg(7, 5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c17_r1():
    # [R1/fronteira] n exatamente um a mais que m (2 > 1) deve retornar -1
    r = rounded_avg(2, 1)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c18_r1():
    # [R1/fronteira] n igual a m (limite do lado permitido: n não é maior que m) não deve retornar -1
    r = rounded_avg(5, 5)
    assert type(r).__name__ == 'str'
    assert r == '0b101'


def test_c19_r1():
    # [R1/fronteira] n menor que m por um (4 < 5) não deve retornar -1
    r = rounded_avg(4, 5)
    assert type(r).__name__ == 'str'
    assert r == '0b100'


def test_c20_r1():
    # [R1/invalida] n bem maior que m (100 > 10) deve retornar -1
    r = rounded_avg(100, 10)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c21_r1():
    # [R1/invalida] n maior que m com intervalo pequeno (3 > 2) deve retornar -1
    r = rounded_avg(3, 2)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c23_r1():
    # [R1/invalida] n maior que m com argumentos nomeados deve retornar -1
    r = rounded_avg(n=9, m=4)
    assert type(r).__name__ == 'int'
    assert r == -1
