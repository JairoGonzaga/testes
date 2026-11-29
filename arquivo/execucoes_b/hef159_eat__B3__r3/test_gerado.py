"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef159_eat."""

import math

import pytest

from alvo import eat


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: come o suficiente e sobram cenouras (eat(5,6,10) -> [11,4])
    r = eat(5, 6, 10)
    assert type(r).__name__ == 'list'
    assert r == [11, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: sobra apenas uma cenoura (eat(4,8,9) -> [12,1])
    r = eat(4, 8, 9)
    assert type(r).__name__ == 'list'
    assert r == [12, 1]


def test_c3_r1():
    # [R1/fronteira] Exemplo da docstring: estoque exatamente igual à necessidade, sobra zero (eat(1,10,10) -> [11,0])
    r = eat(1, 10, 10)
    assert type(r).__name__ == 'list'
    assert r == [11, 0]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: estoque insuficiente, come tudo e continua com fome (eat(2,11,5) -> [7,0])
    r = eat(2, 11, 5)
    assert type(r).__name__ == 'list'
    assert r == [7, 0]


def test_c5_r1():
    # [R1/fronteira] Necessidade zero: não come nada, total permanece igual e estoque inalterado
    r = eat(3, 0, 7)
    assert type(r).__name__ == 'list'
    assert r == [3, 7]


def test_c6_r1():
    # [R1/fronteira] Estoque zero com necessidade positiva: não há o que comer, come zero
    r = eat(3, 4, 0)
    assert type(r).__name__ == 'list'
    assert r == [3, 0]


def test_c7_r1():
    # [R1/fronteira] Já comeu zero, necessidade e estoque ambos zero
    r = eat(0, 0, 0)
    assert type(r).__name__ == 'list'
    assert r == [0, 0]


def test_c8_r1():
    # [R1/fronteira] Já comeu zero e come tudo que precisa com estoque suficiente
    r = eat(0, 3, 5)
    assert type(r).__name__ == 'list'
    assert r == [3, 2]


def test_c9_r1():
    # [R1/fronteira] Estoque é exatamente um a mais que a necessidade (sobra 1)
    r = eat(2, 4, 5)
    assert type(r).__name__ == 'list'
    assert r == [6, 1]


def test_c10_r1():
    # [R1/fronteira] Estoque é exatamente um a menos que a necessidade (insuficiente, come tudo, sobra 0)
    r = eat(2, 4, 3)
    assert type(r).__name__ == 'list'
    assert r == [5, 0]


def test_c11_r1():
    # [R1/normal] Necessidade igual a 1 com estoque suficiente
    r = eat(7, 1, 2)
    assert type(r).__name__ == 'list'
    assert r == [8, 1]


def test_c12_r1():
    # [R1/normal] Estoque 1 e necessidade 1: come exatamente a única cenoura
    r = eat(0, 1, 1)
    assert type(r).__name__ == 'list'
    assert r == [1, 0]


def test_c13_r1():
    # [R1/normal] Estoque 1 com necessidade 2: come a única cenoura e fica com fome
    r = eat(0, 2, 1)
    assert type(r).__name__ == 'list'
    assert r == [1, 0]


def test_c14_r1():
    # [R1/fronteira] Valor máximo de número (1000) com necessidade zero
    r = eat(1000, 0, 5)
    assert type(r).__name__ == 'list'
    assert r == [1000, 5]


def test_c15_r1():
    # [R1/fronteira] Valor máximo de estoque (1000) com necessidade pequena
    r = eat(0, 2, 1000)
    assert type(r).__name__ == 'list'
    assert r == [2, 998]


def test_c16_r1():
    # [R1/fronteira] Valor máximo de necessidade (1000) com estoque insuficiente
    r = eat(0, 1000, 10)
    assert type(r).__name__ == 'list'
    assert r == [10, 0]


def test_c17_r1():
    # [R1/fronteira] Todos os valores nos máximos (1000,1000,1000): come 1000 e sobra zero, total 2000 após comer 1000
    r = eat(1000, 1000, 1000)
    assert type(r).__name__ == 'list'
    assert r == [2000, 0]


def test_c18_r1():
    # [R1/fronteira] Todos os valores no mínimo (0,0,0) já coberto; aqui número 0, necessidade 1000, estoque 1000 (come tudo que precisa)
    r = eat(0, 1000, 1000)
    assert type(r).__name__ == 'list'
    assert r == [1000, 0]


def test_c19_r1():
    # [R1/normal] Número alto com necessidade menor que estoque, verificação do total acumulado
    r = eat(900, 50, 100)
    assert type(r).__name__ == 'list'
    assert r == [950, 50]


def test_c20_r1():
    # [R1/normal] Estoque grande com necessidade grande, sobra depois de comer
    r = eat(10, 20, 35)
    assert type(r).__name__ == 'list'
    assert r == [30, 15]


def test_c21_r1():
    # [R1/invalida] Argumento number negativo: fora do domínio definido pelas restrições (entrada inválida)
    r = eat(-1, 2, 5)
    assert type(r).__name__ == 'list'
    assert r == [1, 3]


def test_c22_r1():
    # [R1/invalida] Argumento need negativo: fora do domínio definido pelas restrições
    r = eat(1, -2, 5)
    assert type(r).__name__ == 'list'
    assert r == [-1, 7]


def test_c23_r1():
    # [R1/invalida] Argumento remaining negativo: fora do domínio definido pelas restrições
    r = eat(1, 2, -5)
    assert type(r).__name__ == 'list'
    assert r == [-4, 0]


def test_c24_r1():
    # [R1/invalida] number acima do limite superior 1000 (1001): fora do domínio
    r = eat(1001, 2, 5)
    assert type(r).__name__ == 'list'
    assert r == [1003, 3]


def test_c25_r1():
    # [R1/invalida] need acima do limite superior 1000 (1001): fora do domínio
    r = eat(1, 1001, 5)
    assert type(r).__name__ == 'list'
    assert r == [6, 0]


def test_c26_r1():
    # [R1/invalida] remaining acima do limite superior 1000 (1001): fora do domínio
    r = eat(1, 2, 1001)
    assert type(r).__name__ == 'list'
    assert r == [3, 999]
