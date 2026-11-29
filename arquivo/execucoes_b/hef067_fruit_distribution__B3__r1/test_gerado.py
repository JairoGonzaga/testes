"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef067_fruit_distribution."""

import math

import pytest

from alvo import fruit_distribution


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 5 maçãs e 6 laranjas em 19 frutas, esperado 8 mangas
    r = fruit_distribution('5 apples and 6 oranges', 19)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com zero maçãs: 0 maçãs e 1 laranja em 3 frutas, esperado 2 mangas
    r = fruit_distribution('0 apples and 1 oranges', 3)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com cesta grande: 2 maçãs e 3 laranjas em 100 frutas, esperado 95 mangas
    r = fruit_distribution('2 apples and 3 oranges', 100)
    assert type(r).__name__ == 'int'
    assert r == 95


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com muitas maçãs: 100 maçãs e 1 laranja em 120 frutas, esperado 19 mangas
    r = fruit_distribution('100 apples and 1 oranges', 120)
    assert type(r).__name__ == 'int'
    assert r == 19


def test_c5_r1():
    # [R1/normal] Pequeno caso simples: 1 maçã e 1 laranja em 5 frutas, esperado 3 mangas
    r = fruit_distribution('1 apples and 1 oranges', 5)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c6_r1():
    # [R1/normal] Números diferentes de maçãs e laranjas em cesta média: 3 maçãs e 7 laranjas em 15 frutas, esperado 5 mangas
    r = fruit_distribution('3 apples and 7 oranges', 15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c7_r1():
    # [R1/normal] Ordem invertida (laranjas antes de maçãs), verificando que a string é interpretada pelos números: 4 laranjas e 2 maçãs em 10 frutas, esperado 4 mangas
    r = fruit_distribution('2 apples and 4 oranges', 10)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c8_r1():
    # [R1/fronteira] Zero maçãs e zero laranjas: todas as frutas são mangas, esperado n
    r = fruit_distribution('0 apples and 0 oranges', 7)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c9_r1():
    # [R1/fronteira] Total de frutas igual à soma de maçãs e laranjas: nenhuma manga, esperado 0
    r = fruit_distribution('4 apples and 6 oranges', 10)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] Uma manga a mais que a soma de maçãs e laranjas: esperado 1
    r = fruit_distribution('4 apples and 6 oranges', 11)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] Uma fruta a menos que a soma: resultado negativo nas regras (n - maçãs - laranjas = -1), caso de fronteira do limite inferior do total
    r = fruit_distribution('4 apples and 6 oranges', 9)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c12_r1():
    # [R1/fronteira] Maçãs apenas, sem laranjas, zero laranjas com n maior que maçãs: 5 maçãs e 0 laranjas em 8 frutas, esperado 3
    r = fruit_distribution('5 apples and 0 oranges', 8)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c13_r1():
    # [R1/fronteira] Laranjas apenas, zero maçãs com total de uma fruta: 0 maçãs e 1 laranja em 1 fruta, esperado 0
    r = fruit_distribution('0 apples and 1 oranges', 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/normal] Números de dois dígitos nas duas frutas: 12 maçãs e 13 laranjas em 30 frutas, esperado 5 mangas
    r = fruit_distribution('12 apples and 13 oranges', 30)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c15_r1():
    # [R1/normal] Caso com quantidades iguais de maçãs e laranjas: 2 maçãs e 2 laranjas em 9 frutas, esperado 5 mangas
    r = fruit_distribution('2 apples and 2 oranges', 9)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c16_r1():
    # [R1/normal] Total grande com poucas frutas específicas: 1 maçã e 0 laranjas em 50 frutas, esperado 49 mangas
    r = fruit_distribution('1 apples and 0 oranges', 50)
    assert type(r).__name__ == 'int'
    assert r == 49


def test_c18_r1():
    # [R1/invalida] Total de frutas zero com maçãs e laranjas positivas: resultado seria negativo pela fórmula n - maçãs - laranjas
    r = fruit_distribution('2 apples and 3 oranges', 0)
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c19_r1():
    # [R1/normal] Caso com uma única laranja e muitas frutas: 0 maçãs e 1 laranja em 100 frutas, esperado 99 mangas
    r = fruit_distribution('0 apples and 1 oranges', 100)
    assert type(r).__name__ == 'int'
    assert r == 99


def test_c20_r1():
    # [R1/normal] Caso com quantidades moderadas e total maior: 7 maçãs e 8 laranjas em 40 frutas, esperado 25 mangas
    r = fruit_distribution('7 apples and 8 oranges', 40)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c21_r1():
    # [R1/fronteira] Caso de zero em ambas as frutas com total de uma fruta: esperado 1 manga
    r = fruit_distribution('0 apples and 0 oranges', 1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c22_r1():
    # [R1/normal] Maçãs maiores que laranjas em cesta pequena: 6 maçãs e 2 laranjas em 12 frutas, esperado 4 mangas
    r = fruit_distribution('6 apples and 2 oranges', 12)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c23_r1():
    # [R1/normal] Laranjas maiores que maçãs em cesta pequena: 2 maçãs e 6 laranjas em 12 frutas, esperado 4 mangas
    r = fruit_distribution('2 apples and 6 oranges', 12)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c24_r1():
    # [R1/invalida] Número de frutas negativo, fora do domínio descrito pela assinatura (quantidade total de frutas não pode ser negativa)
    r = fruit_distribution('1 apples and 1 oranges', -5)
    assert type(r).__name__ == 'int'
    assert r == -7
