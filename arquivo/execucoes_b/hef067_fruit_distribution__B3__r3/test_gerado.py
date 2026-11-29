"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef067_fruit_distribution."""

import math

import pytest

from alvo import fruit_distribution


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 5 maçãs e 6 laranjas em 19 frutas resulta em 8 mangas
    r = fruit_distribution('5 apples and 6 oranges', 19)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com zero maçãs: 0 maçãs e 1 laranja em 3 frutas resulta em 2 mangas
    r = fruit_distribution('0 apples and 1 oranges', 3)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com cesta grande: 2 maçãs e 3 laranjas em 100 frutas resulta em 95 mangas
    r = fruit_distribution('2 apples and 3 oranges', 100)
    assert type(r).__name__ == 'int'
    assert r == 95


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com muitas maçãs: 100 maçãs e 1 laranja em 120 frutas resulta em 19 mangas
    r = fruit_distribution('100 apples and 1 oranges', 120)
    assert type(r).__name__ == 'int'
    assert r == 19


def test_c5_r1():
    # [R1/normal] Pequeno caso simples: 1 maçã e 1 laranja em 5 frutas resulta em 3 mangas
    r = fruit_distribution('1 apples and 1 oranges', 5)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c6_r1():
    # [R1/normal] Ordem invertida no texto: 4 laranjas e 2 maçãs em 10 frutas resulta em 4 mangas
    r = fruit_distribution('4 oranges and 2 apples', 10)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/normal] Valores iguais: 3 maçãs e 3 laranjas em 10 frutas resulta em 4 mangas
    r = fruit_distribution('3 apples and 3 oranges', 10)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c8_r1():
    # [R1/fronteira] Limite: zero maçãs e zero laranjas com total 7 resulta em 7 mangas
    r = fruit_distribution('0 apples and 0 oranges', 7)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c9_r1():
    # [R1/fronteira] Limite: total igual à soma de maçãs e laranjas resulta em 0 mangas
    r = fruit_distribution('4 apples and 6 oranges', 10)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] Limite: total de 1 fruta com 1 maçã resulta em 0 mangas
    r = fruit_distribution('1 apples and 0 oranges', 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/fronteira] Limite: total de 1 fruta com 1 laranja resulta em 0 mangas
    r = fruit_distribution('0 apples and 1 oranges', 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Limite: total de 0 frutas com zero maçãs e zero laranjas resulta em 0 mangas
    r = fruit_distribution('0 apples and 0 oranges', 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] Limite: soma de maçãs e laranjas igual ao total com valores maiores resulta em 0 mangas
    r = fruit_distribution('50 apples and 50 oranges', 100)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Limite: uma unidade acima da soma de frutas resulta em 1 manga
    r = fruit_distribution('4 apples and 6 oranges', 11)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Limite: uma unidade abaixo da soma de frutas com valores grandes, deixando apenas o total invalido
    r = fruit_distribution('50 apples and 50 oranges', 99)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c16_r1():
    # [R1/normal] Somente maçãs na string com laranjas zero e total 10 resulta em 6 mangas
    r = fruit_distribution('4 apples and 0 oranges', 10)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c17_r1():
    # [R1/normal] Somente laranjas na string com maçãs zero e total 10 resulta em 6 mangas
    r = fruit_distribution('0 apples and 4 oranges', 10)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c18_r1():
    # [R1/normal] Números de dois dígitos: 12 maçãs e 15 laranjas em 40 frutas resulta em 13 mangas
    r = fruit_distribution('12 apples and 15 oranges', 40)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c19_r1():
    # [R1/normal] Total maior com poucas frutas: 1 maçã e 2 laranjas em 50 frutas resulta em 47 mangas
    r = fruit_distribution('1 apples and 2 oranges', 50)
    assert type(r).__name__ == 'int'
    assert r == 47


def test_c20_r1():
    # [R1/invalida] Entrada inválida: soma de maçãs e laranjas excede o total, resultando em número negativo de mangas
    r = fruit_distribution('5 apples and 6 oranges', 10)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c21_r1():
    # [R1/invalida] Entrada inválida: total negativo com quantidades não negativas
    r = fruit_distribution('1 apples and 1 oranges', -5)
    assert type(r).__name__ == 'int'
    assert r == -7
