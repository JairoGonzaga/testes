"""Testes gerados pela condição B (agente) para hef159_eat."""

import math

import pytest

from alvo import eat


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: come 6 com 10 disponíveis, total 11, sobram 4
    assert eat(5, 6, 10) == [11, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: come 8 com 9 disponíveis, total 12, sobra 1
    assert eat(4, 8, 9) == [12, 1]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: come 10 com 10 disponíveis, total 11, sobram 0
    assert eat(1, 10, 10) == [11, 0]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: faltam cenouras, come todas as 5 restantes, total 7, sobram 0
    assert eat(2, 11, 5) == [7, 0]


def test_c5_r1():
    # [R1/fronteira] Necessidade zero: nada é comido, o total permanece e o estoque é preservado
    assert eat(5, 0, 10) == [5, 10]


def test_c6_r1():
    # [R1/fronteira] Estoque zero: não há cenouras para comer, o total permanece e nada sobra
    assert eat(5, 6, 0) == [5, 0]


def test_c7_r1():
    # [R1/fronteira] Estoque exatamente igual à necessidade: come tudo que precisa e sobra zero
    assert eat(3, 4, 4) == [7, 0]


def test_c8_r1():
    # [R1/fronteira] Zero já comidas, necessidade igual ao estoque
    assert eat(0, 7, 7) == [7, 0]


def test_c9_r1():
    # [R1/fronteira] Todos os valores zerados
    assert eat(0, 0, 0) == [0, 0]


def test_c10_r1():
    # [R1/fronteira] Valores máximos permitidos com estoque suficiente
    assert eat(0, 1000, 1000) == [1000, 0]


def test_c11_r1():
    # [R1/fronteira] Valores máximos com estoque insuficiente: come todo o estoque de 1000
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_c12_r1():
    # [R1/fronteira] Número já comido máximo, necessidade zero, estoque máximo
    assert eat(1000, 0, 1000) == [1000, 1000]


def test_c13_r1():
    # [R1/normal] Necessidade maior que o estoque com estoque parcial: come tudo e fica com fome, sobra zero
    assert eat(10, 500, 300) == [310, 0]


def test_c14_r1():
    # [R1/normal] Estoque sobra parcialmente quando a necessidade é menor que o disponível
    assert eat(100, 50, 200) == [150, 150]


def test_c15_r1():
    # [R1/fronteira] Necessidade exceder o estoque em apenas 1 unidade: come tudo e sobra zero
    assert eat(0, 5, 4) == [4, 0]
