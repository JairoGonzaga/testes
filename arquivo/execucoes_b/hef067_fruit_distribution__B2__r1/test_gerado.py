"""Testes gerados pela condição B2 (agente v2) para hef067_fruit_distribution."""

import math

import pytest

from alvo import fruit_distribution


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 19 frutas, 5 maçãs e 6 laranjas resultam em 8 mangas
    assert fruit_distribution('5 apples and 6 oranges', 19) == 8


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com zero maçãs: 3 frutas, 0 maçãs e 1 laranja resultam em 2 mangas
    assert fruit_distribution('0 apples and 1 oranges', 3) == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com total grande: 100 frutas, 2 maçãs e 3 laranjas resultam em 95 mangas
    assert fruit_distribution('2 apples and 3 oranges', 100) == 95


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com muitas maçãs: 120 frutas, 100 maçãs e 1 laranja resultam em 19 mangas
    assert fruit_distribution('100 apples and 1 oranges', 120) == 19


def test_c5_r1():
    # [R1/normal] Caso geral com valores pequenos: 10 frutas, 3 maçãs e 2 laranjas resultam em 5 mangas
    assert fruit_distribution('3 apples and 2 oranges', 10) == 5


def test_c6_r1():
    # [R1/normal] Caso geral: 50 frutas, 20 maçãs e 10 laranjas resultam em 20 mangas
    assert fruit_distribution('20 apples and 10 oranges', 50) == 20


def test_c7_r1():
    # [R1/normal] Caso geral: 7 frutas, 1 maçã e 1 laranja resultam em 5 mangas
    assert fruit_distribution('1 apples and 1 oranges', 7) == 5


def test_c8_r1():
    # [R1/normal] Caso geral com números de dois dígitos: 45 frutas, 12 maçãs e 15 laranjas resultam em 18 mangas
    assert fruit_distribution('12 apples and 15 oranges', 45) == 18


def test_c9_r1():
    # [R1/normal] Caso geral com muitas laranjas: 30 frutas, 0 maçãs e 25 laranjas resultam em 5 mangas
    assert fruit_distribution('0 apples and 25 oranges', 30) == 5


def test_c10_r1():
    # [R1/normal] Caso geral: 1000 frutas, 300 maçãs e 200 laranjas resultam em 500 mangas
    assert fruit_distribution('300 apples and 200 oranges', 1000) == 500


def test_c11_r1():
    # [R1/fronteira] Limite inferior: maçãs e laranjas zero com total zero resultam em zero mangas
    assert fruit_distribution('0 apples and 0 oranges', 0) == 0


def test_c12_r1():
    # [R1/fronteira] Limite: total igual à soma de maçãs e laranjas resulta em zero mangas
    assert fruit_distribution('4 apples and 6 oranges', 10) == 0


def test_c13_r1():
    # [R1/fronteira] Limite: uma unidade acima da soma de maçãs e laranjas resulta em uma manga
    assert fruit_distribution('4 apples and 6 oranges', 11) == 1


def test_c14_r1():
    # [R1/fronteira] Limite: uma unidade abaixo da soma de maçãs e laranjas gera contagem negativa de mangas
    assert fruit_distribution('4 apples and 6 oranges', 9) == -1


def test_c15_r1():
    # [R1/fronteira] Limite: apenas maçãs, sem laranjas, com total igual às maçãs resulta em zero mangas
    assert fruit_distribution('7 apples and 0 oranges', 7) == 0


def test_c16_r1():
    # [R1/fronteira] Limite: apenas laranjas, sem maçãs, com total maior em uma unidade resulta em uma manga
    assert fruit_distribution('0 apples and 5 oranges', 6) == 1


def test_c17_r1():
    # [R1/normal] Caso com total grande: 10**6 frutas, 1 maçã e 1 laranja resultam em 999998 mangas
    assert fruit_distribution('1 apples and 1 oranges', 10**6) == 999998


def test_c18_r1():
    # [R1/normal] Caso com ordem diferente dos tipos de fruta: 8 frutas, 2 laranjas e 1 maçã resultam em 5 mangas
    assert fruit_distribution('1 apples and 2 oranges', 8) == 5


def test_c19_r1():
    # [R1/invalida] Total de frutas negativo não é válido, pois não representa quantidade de frutas
    with pytest.raises(ValueError):
        fruit_distribution('1 apples and 1 oranges', -5)


def test_c20_r1():
    # [R1/invalida] String sem o formato esperado de maçãs e laranjas não pode ser interpretada
    with pytest.raises(ValueError):
        fruit_distribution('abc', 10)


def test_c21_r1():
    # [R1/invalida] String vazia não contém quantidades de maçãs e laranjas e não pode ser interpretada
    with pytest.raises(ValueError):
        fruit_distribution('', 10)


def test_c22_r1():
    # [R1/invalida] Total de frutas com tipo não numérico não pode ser usado como contagem
    with pytest.raises(TypeError):
        fruit_distribution('1 apples and 1 oranges', 'dez')
