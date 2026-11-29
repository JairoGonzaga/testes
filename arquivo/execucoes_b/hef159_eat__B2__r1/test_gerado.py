"""Testes gerados pela condição B2 (agente v2) para hef159_eat."""

import math

import pytest

from alvo import eat


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: comeu 5, precisa de 6, há 10 em estoque -> total 11, sobram 4
    assert eat(5, 6, 10) == [11, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: comeu 4, precisa de 8, há 9 em estoque -> total 12, sobram 1
    assert eat(4, 8, 9) == [12, 1]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: comeu 1, precisa de 10, há 10 em estoque -> total 11, sobram 0
    assert eat(1, 10, 10) == [11, 0]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: comeu 2, precisa de 11, há 5 em estoque (insuficiente) -> come os 5 restantes, total 7, sobram 0
    assert eat(2, 11, 5) == [7, 0]


def test_c5_r1():
    # [R1/normal] Estoque suficiente com folga: come exatamente a necessidade e sobra o restante
    assert eat(3, 4, 20) == [7, 16]


def test_c6_r1():
    # [R1/normal] Já comeu muito, necessidade pequena, estoque grande
    assert eat(100, 1, 500) == [101, 499]


def test_c7_r1():
    # [R1/normal] Necessidade zero: nada é comido, retorna o consumo atual e o estoque inteiro
    assert eat(7, 0, 15) == [7, 15]


def test_c8_r1():
    # [R1/normal] Nenhum consumo prévio e necessidade atendida exatamente pelo estoque
    assert eat(0, 5, 5) == [5, 0]


def test_c9_r1():
    # [R1/normal] Nenhum consumo prévio, necessidade menor que estoque
    assert eat(0, 3, 10) == [3, 7]


def test_c10_r1():
    # [R1/normal] Estoque zero com necessidade positiva: nada é comido, permanece com o consumo anterior
    assert eat(4, 6, 0) == [4, 0]


def test_c11_r1():
    # [R1/normal] Estoque zero e necessidade zero
    assert eat(4, 0, 0) == [4, 0]


def test_c12_r1():
    # [R1/normal] Tudo zero
    assert eat(0, 0, 0) == [0, 0]


def test_c13_r1():
    # [R1/normal] Estoque insuficiente por apenas uma unidade: come todo o estoque e permanece com fome
    assert eat(10, 5, 4) == [14, 0]


def test_c14_r1():
    # [R1/normal] Estoque insuficiente, consumo prévio alto
    assert eat(50, 100, 30) == [80, 0]


def test_c15_r1():
    # [R1/fronteira] Limite superior de todas as variáveis (1000): estoque suficiente
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_c16_r1():
    # [R1/fronteira] Limite superior de number e need com estoque zero
    assert eat(1000, 1000, 0) == [1000, 0]


def test_c17_r1():
    # [R1/fronteira] Limite inferior de todas as variáveis (0)
    assert eat(0, 0, 0) == [0, 0]


def test_c18_r1():
    # [R1/fronteira] number no limite superior, need zero, estoque máximo
    assert eat(1000, 0, 1000) == [1000, 1000]


def test_c19_r1():
    # [R1/fronteira] need no limite superior, estoque no limite superior, number zero
    assert eat(0, 1000, 1000) == [1000, 0]


def test_c20_r1():
    # [R1/fronteira] need no limite superior com estoque um a menos que a necessidade: come tudo e fica com fome
    assert eat(0, 1000, 999) == [999, 0]
