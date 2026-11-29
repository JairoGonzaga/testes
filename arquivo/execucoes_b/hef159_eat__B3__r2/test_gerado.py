"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef159_eat."""

import math

import pytest

from alvo import eat


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: eat(5, 6, 10) -> [11, 4]
    r = eat(5, 6, 10)
    assert type(r).__name__ == 'list'
    assert r == [11, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: eat(4, 8, 9) -> [12, 1]
    r = eat(4, 8, 9)
    assert type(r).__name__ == 'list'
    assert r == [12, 1]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: eat(1, 10, 10) -> [11, 0] (estoque exatamente igual ao necessário)
    r = eat(1, 10, 10)
    assert type(r).__name__ == 'list'
    assert r == [11, 0]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: eat(2, 11, 5) -> [7, 0] (estoque insuficiente, come tudo)
    r = eat(2, 11, 5)
    assert type(r).__name__ == 'list'
    assert r == [7, 0]


def test_c5_r1():
    # [R1/normal] Caso simples com números pequenos: come 2 com estoque sobrando
    r = eat(1, 2, 5)
    assert type(r).__name__ == 'list'
    assert r == [3, 3]


def test_c6_r1():
    # [R1/normal] Caso com estoque suficiente e sobra maior que zero
    r = eat(3, 4, 20)
    assert type(r).__name__ == 'list'
    assert r == [7, 16]


def test_c7_r1():
    # [R1/normal] Caso com estoque insuficiente em valores pequenos
    r = eat(3, 5, 4)
    assert type(r).__name__ == 'list'
    assert r == [7, 0]


def test_c8_r1():
    # [R1/normal] Caso com entradas de magnitude média, estoque suficiente
    r = eat(100, 50, 200)
    assert type(r).__name__ == 'list'
    assert r == [150, 150]


def test_c9_r1():
    # [R1/normal] Caso com entradas de magnitude média, estoque insuficiente
    r = eat(100, 50, 30)
    assert type(r).__name__ == 'list'
    assert r == [130, 0]


def test_c10_r1():
    # [R1/normal] Uso de argumentos nomeados em ordem diferente da assinatura
    r = eat(number=5, need=6, remaining=10)
    assert type(r).__name__ == 'list'
    assert r == [11, 4]


def test_c11_r1():
    # [R1/normal] Argumentos nomeados com estoque insuficiente
    r = eat(number=2, need=11, remaining=5)
    assert type(r).__name__ == 'list'
    assert r == [7, 0]


def test_c12_r1():
    # [R1/fronteira] Limite inferior: number = 0, need = 0, remaining = 0
    r = eat(0, 0, 0)
    assert type(r).__name__ == 'list'
    assert r == [0, 0]


def test_c13_r1():
    # [R1/fronteira] Limite inferior: need = 0 com estoque disponível, não come nada
    r = eat(4, 0, 7)
    assert type(r).__name__ == 'list'
    assert r == [4, 7]


def test_c14_r1():
    # [R1/fronteira] Limite inferior: remaining = 0 com need > 0, nada a comer
    r = eat(4, 3, 0)
    assert type(r).__name__ == 'list'
    assert r == [4, 0]


def test_c15_r1():
    # [R1/fronteira] Limite inferior: number = 0 com comida normal
    r = eat(0, 3, 5)
    assert type(r).__name__ == 'list'
    assert r == [3, 2]


def test_c16_r1():
    # [R1/fronteira] Limite superior: valores iguais a 1000, need exatamente igual ao estoque
    r = eat(1000, 1000, 1000)
    assert type(r).__name__ == 'list'
    assert r == [2000, 0]


def test_c17_r1():
    # [R1/fronteira] Limite superior: need = 1000 com estoque insuficiente
    r = eat(0, 1000, 999)
    assert type(r).__name__ == 'list'
    assert r == [999, 0]


def test_c18_r1():
    # [R1/fronteira] Limite superior: number = 1000 com need = 0
    r = eat(1000, 0, 1000)
    assert type(r).__name__ == 'list'
    assert r == [1000, 1000]


def test_c19_r1():
    # [R1/fronteira] Estoque exatamente igual à fome, valores pequenos
    r = eat(2, 3, 3)
    assert type(r).__name__ == 'list'
    assert r == [5, 0]


def test_c20_r1():
    # [R1/fronteira] Estoque exatamente uma unidade menor que a fome
    r = eat(2, 3, 2)
    assert type(r).__name__ == 'list'
    assert r == [4, 0]


def test_c21_r1():
    # [R1/invalida] number negativo, fora da restrição 0 <= number
    r = eat(-1, 3, 5)
    assert type(r).__name__ == 'list'
    assert r == [2, 2]


def test_c22_r1():
    # [R1/invalida] need negativo, fora da restrição 0 <= need
    r = eat(2, -1, 5)
    assert type(r).__name__ == 'list'
    assert r == [1, 6]


def test_c23_r1():
    # [R1/invalida] remaining negativo, fora da restrição 0 <= remaining
    r = eat(2, 3, -1)
    assert type(r).__name__ == 'list'
    assert r == [1, 0]


def test_c24_r1():
    # [R1/invalida] number acima do limite 1000
    r = eat(1001, 3, 5)
    assert type(r).__name__ == 'list'
    assert r == [1004, 2]


def test_c25_r1():
    # [R1/invalida] need acima do limite 1000
    r = eat(2, 1001, 5)
    assert type(r).__name__ == 'list'
    assert r == [7, 0]


def test_c26_r1():
    # [R1/invalida] remaining acima do limite 1000
    r = eat(2, 3, 1001)
    assert type(r).__name__ == 'list'
    assert r == [5, 998]
