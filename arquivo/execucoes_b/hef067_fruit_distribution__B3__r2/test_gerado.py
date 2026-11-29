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
    # [R1/fronteira] Total exatamente igual à soma de maçãs e laranjas: nenhuma manga deve restar (resultado 0)
    r = fruit_distribution('2 apples and 3 oranges', 5)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/fronteira] Total igual à soma com uma manga de diferença (resultado 1)
    r = fruit_distribution('2 apples and 3 oranges', 6)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/fronteira] Zero maçãs e zero laranjas: todas as frutas são mangas
    r = fruit_distribution('0 apples and 0 oranges', 7)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c8_r1():
    # [R1/fronteira] Cesta vazia: zero frutas no total e sem maçãs nem laranjas (resultado 0)
    r = fruit_distribution('0 apples and 0 oranges', 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/fronteira] Apenas maçãs, sem laranjas, com total exato (resultado 0)
    r = fruit_distribution('4 apples and 0 oranges', 4)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] Apenas laranjas, sem maçãs, com uma manga restante (resultado 1)
    r = fruit_distribution('0 apples and 5 oranges', 6)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] Valores de um dígito: 1 maçã e 1 laranja em 3 frutas resulta em 1 manga
    r = fruit_distribution('1 apples and 1 oranges', 3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] Mesma quantidade de maçãs e laranjas, total maior que a soma (resultado 2)
    r = fruit_distribution('3 apples and 3 oranges', 8)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c13_r1():
    # [R1/normal] Números com mais de um dígito e cesta média: 12 maçãs e 15 laranjas em 50 frutas resulta em 23 mangas
    r = fruit_distribution('12 apples and 15 oranges', 50)
    assert type(r).__name__ == 'int'
    assert r == 23


def test_c14_r1():
    # [R1/normal] Somente maçãs em cesta pequena com uma manga (resultado 1)
    r = fruit_distribution('7 apples and 0 oranges', 8)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/normal] Somente laranjas em cesta maior: 0 maçãs e 9 laranjas em 20 frutas resulta em 11 mangas
    r = fruit_distribution('0 apples and 9 oranges', 20)
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c16_r1():
    # [R1/normal] Ordem invertida no texto, maçãs e laranjas com valores distintos: 8 maçãs e 2 laranjas em 15 frutas resulta em 5 mangas
    r = fruit_distribution('8 apples and 2 oranges', 15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c17_r1():
    # [R1/normal] Total grande com poucas maçãs e laranjas: 1 maçã e 1 laranja em 1000 frutas resulta em 998 mangas
    r = fruit_distribution('1 apples and 1 oranges', 1000)
    assert type(r).__name__ == 'int'
    assert r == 998


def test_c18_r1():
    # [R1/normal] Valores de dois dígitos iguais: 10 maçãs e 10 laranjas em 25 frutas resulta em 5 mangas
    r = fruit_distribution('10 apples and 10 oranges', 25)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c19_r1():
    # [R1/invalida] Total menor que a soma de maçãs e laranjas: o resultado seria negativo, comportamento não definido pelas regras
    r = fruit_distribution('5 apples and 6 oranges', 10)
    assert type(r).__name__ == 'int'
    assert r == -1
