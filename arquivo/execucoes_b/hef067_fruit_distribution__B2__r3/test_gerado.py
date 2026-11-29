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
    # [R1/normal] Zero maçãs e zero laranjas: todas as frutas são mangas
    assert fruit_distribution('0 apples and 0 oranges', 10) == 10


def test_c6_r1():
    # [R1/normal] Maçãs e laranjas iguais ao total: nenhuma manga
    assert fruit_distribution('5 apples and 5 oranges', 10) == 0


def test_c7_r1():
    # [R1/normal] Apenas maçãs, sem laranjas, com mangas restantes
    assert fruit_distribution('4 apples and 0 oranges', 10) == 6


def test_c8_r1():
    # [R1/normal] Apenas laranjas, sem maçãs, com mangas restantes
    assert fruit_distribution('0 apples and 7 oranges', 12) == 5


def test_c9_r1():
    # [R1/normal] Um de cada fruta com total 3: uma manga restante
    assert fruit_distribution('1 apples and 1 oranges', 3) == 1


def test_c10_r1():
    # [R1/normal] Números de um dígito com total 20: 9 mangas restantes
    assert fruit_distribution('7 apples and 4 oranges', 20) == 9


def test_c11_r1():
    # [R1/normal] Números de dois dígitos em maçãs e laranjas com total 50: 25 mangas
    assert fruit_distribution('15 apples and 10 oranges', 50) == 25


def test_c12_r1():
    # [R1/normal] Quantidade de maçãs maior que a de laranjas com total 1000
    assert fruit_distribution('300 apples and 200 oranges', 1000) == 500


def test_c13_r1():
    # [R1/normal] Quantidade de laranjas maior que a de maçãs com total 1000
    assert fruit_distribution('200 apples and 300 oranges', 1000) == 500


def test_c14_r1():
    # [R1/normal] Ordem invertida no texto (laranjas antes de maçãs) com total 15
    assert fruit_distribution('6 oranges and 2 apples', 15) == 7


def test_c15_r1():
    # [R1/normal] Total grande com valores pequenos: 10**6 frutas, 1 maçã e 1 laranja
    assert fruit_distribution('1 apples and 1 oranges', 10**6) == 10**6 - 2


def test_c16_r1():
    # [R1/fronteira] Limite inferior: total igual à soma das frutas (mangas = 0) com valores diferentes de zero
    assert fruit_distribution('3 apples and 4 oranges', 7) == 0


def test_c17_r1():
    # [R1/fronteira] Limite inferior: uma unidade acima da soma das frutas gera uma manga
    assert fruit_distribution('3 apples and 4 oranges', 8) == 1


def test_c18_r1():
    # [R1/fronteira] Limite inferior: uma unidade abaixo da soma das frutas resulta em manga negativa (aritmética direta)
    assert fruit_distribution('3 apples and 4 oranges', 6) == -1


def test_c19_r1():
    # [R1/fronteira] Limite com zero em tudo: total zero e sem frutas resulta em zero mangas
    assert fruit_distribution('0 apples and 0 oranges', 0) == 0


def test_c20_r1():
    # [R1/invalida] Total não inteiro (string) deve gerar erro de tipo na subtração
    with pytest.raises(TypeError):
        fruit_distribution('5 apples and 6 oranges', '19')
