"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef159_eat."""

import math

import pytest

from alvo import eat


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: come o necessário e sobra comida
    r = eat(5, 6, 10)
    assert type(r).__name__ == 'list'
    assert r == [11, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: sobra 1 cenoura após completar a refeição
    r = eat(4, 8, 9)
    assert type(r).__name__ == 'list'
    assert r == [12, 1]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: estoque exatamente igual à necessidade, sobra zero
    r = eat(1, 10, 10)
    assert type(r).__name__ == 'list'
    assert r == [11, 0]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: estoque insuficiente, come tudo e continua com fome
    r = eat(2, 11, 5)
    assert type(r).__name__ == 'list'
    assert r == [7, 0]


def test_c5_r1():
    # [R1/fronteira] Nenhuma cenoura necessária (need=0): resultado deve manter number e remaining
    r = eat(3, 0, 7)
    assert type(r).__name__ == 'list'
    assert r == [3, 7]


def test_c6_r1():
    # [R1/fronteira] Nenhuma cenoura já comida (number=0) e necessidade atendida
    r = eat(0, 3, 5)
    assert type(r).__name__ == 'list'
    assert r == [3, 2]


def test_c7_r1():
    # [R1/fronteira] Estoque zero: não há o que comer, permanece com fome
    r = eat(2, 4, 0)
    assert type(r).__name__ == 'list'
    assert r == [2, 0]


def test_c8_r1():
    # [R1/fronteira] Tudo zerado: nada comido, nada necessário, nada em estoque
    r = eat(0, 0, 0)
    assert type(r).__name__ == 'list'
    assert r == [0, 0]


def test_c9_r1():
    # [R1/fronteira] Estoque é 1 a mais que a necessidade: sobra exatamente 1
    r = eat(5, 4, 5)
    assert type(r).__name__ == 'list'
    assert r == [9, 1]


def test_c10_r1():
    # [R1/fronteira] Estoque é 1 a menos que a necessidade: come tudo e fica com fome
    r = eat(5, 4, 3)
    assert type(r).__name__ == 'list'
    assert r == [8, 0]


def test_c11_r1():
    # [R1/fronteira] Necessidade de 1 com estoque 1: exatamente atendida, sobra zero
    r = eat(0, 1, 1)
    assert type(r).__name__ == 'list'
    assert r == [1, 0]


def test_c12_r1():
    # [R1/fronteira] Necessidade de 1 com estoque 0: não come nada
    r = eat(0, 1, 0)
    assert type(r).__name__ == 'list'
    assert r == [0, 0]


def test_c13_r1():
    # [R1/normal] Valores grandes dentro do limite superior de 1000 com estoque suficiente
    r = eat(500, 300, 1000)
    assert type(r).__name__ == 'list'
    assert r == [800, 700]


def test_c14_r1():
    # [R1/fronteira] Limite superior de 1000 em number e need, estoque insuficiente
    r = eat(1000, 1000, 1000)
    assert type(r).__name__ == 'list'
    assert r == [2000, 0]


def test_c15_r1():
    # [R1/fronteira] Limite superior em remaining com necessidade pequena
    r = eat(1, 2, 1000)
    assert type(r).__name__ == 'list'
    assert r == [3, 998]


def test_c16_r1():
    # [R1/fronteira] Limite superior de need com estoque 1000 e number pequeno
    r = eat(0, 1000, 1000)
    assert type(r).__name__ == 'list'
    assert r == [1000, 0]


def test_c17_r1():
    # [R1/fronteira] Número já comido no limite superior e necessidade zero
    r = eat(1000, 0, 10)
    assert type(r).__name__ == 'list'
    assert r == [1000, 10]


def test_c18_r1():
    # [R1/normal] Entrada com argumentos nomeados equivalentes ao exemplo da docstring
    r = eat(number=5, need=6, remaining=10)
    assert type(r).__name__ == 'list'
    assert r == [11, 4]


def test_c19_r1():
    # [R1/normal] Caso de fome parcial com números pequenos distintos
    r = eat(7, 2, 3)
    assert type(r).__name__ == 'list'
    assert r == [9, 1]


def test_c20_r1():
    # [R1/fronteira] Número já comido maior que necessidade e estoque suficiente
    r = eat(9, 1, 4)
    assert type(r).__name__ == 'list'
    assert r == [10, 3]


def test_c21_r1():
    # [R1/normal] Estoque grande, necessidade pequena: total comido e sobra corretos
    r = eat(10, 5, 100)
    assert type(r).__name__ == 'list'
    assert r == [15, 95]


def test_c22_r1():
    # [R1/fronteira] Necessidade maior que estoque por 1, com número já comido alto
    r = eat(50, 20, 19)
    assert type(r).__name__ == 'list'
    assert r == [69, 0]
