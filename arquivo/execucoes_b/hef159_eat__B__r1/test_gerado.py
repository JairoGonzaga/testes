"""Testes gerados pela condição B (agente) para hef159_eat."""

import math

import pytest

from alvo import eat


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: come 6 com 10 disponíveis, total 11 e sobram 4
    assert eat(5, 6, 10) == [11, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: come 8 com 9 disponíveis, total 12 e sobra 1
    assert eat(4, 8, 9) == [12, 1]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: necessidade igual ao estoque, total 11 e sobra 0
    assert eat(1, 10, 10) == [11, 0]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: estoque insuficiente, come todo o estoque (5) e total 7, sobra 0
    assert eat(2, 11, 5) == [7, 0]


def test_c5_r1():
    # [R1/fronteira] Necessidade zero: nada é comido, total permanece igual e sobra o estoque inteiro
    assert eat(5, 0, 10) == [5, 10]


def test_c6_r1():
    # [R1/fronteira] Estoque zero: não há cenouras para comer, total igual ao já comido e sobra 0
    assert eat(5, 6, 0) == [5, 0]


def test_c7_r1():
    # [R1/fronteira] Já comeu zero e não precisa de nada: retorno [0, remaining]
    assert eat(0, 0, 7) == [0, 7]


def test_c8_r1():
    # [R1/fronteira] Todos os valores zero: retorno [0, 0]
    assert eat(0, 0, 0) == [0, 0]


def test_c9_r1():
    # [R1/fronteira] Limites máximos (1000) com estoque suficiente: total 2000, sobra 0
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_c10_r1():
    # [R1/fronteira] Já comeu o máximo e necessidade zero com estoque máximo: retorno [1000, 1000]
    assert eat(1000, 0, 1000) == [1000, 1000]


def test_c11_r1():
    # [R1/fronteira] Estoque exatamente igual à necessidade, com valores não nulos
    assert eat(3, 4, 4) == [7, 0]


def test_c12_r1():
    # [R1/fronteira] Estoque uma unidade abaixo da necessidade: come todo o estoque, sobra 0 e fica com fome
    assert eat(3, 4, 3) == [6, 0]


def test_c13_r1():
    # [R1/fronteira] Estoque uma unidade acima da necessidade: sobra exatamente 1
    assert eat(3, 4, 5) == [7, 1]


def test_c14_r1():
    # [R1/normal] Argumentos passados por palavra-chave produzem o mesmo resultado do exemplo
    assert eat(number=5, need=6, remaining=10) == [11, 4]


def test_c15_r1():
    # [R1/normal] Caso de estoque insuficiente com número pequeno: come tudo e permanece com fome
    assert eat(0, 5, 2) == [2, 0]
