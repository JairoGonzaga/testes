"""Testes gerados pela condição B2 (agente v2) para hef159_eat."""

import math

import pytest

from alvo import eat


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: come 6 com 10 disponíveis, sobram 4
    assert eat(5, 6, 10) == [11, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: come 8 com 9 disponíveis, sobra 1
    assert eat(4, 8, 9) == [12, 1]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: come exatamente todo o estoque restante (10 de 10), sobra 0 e a fome é saciada
    assert eat(1, 10, 10) == [11, 0]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: estoque insuficiente, come todo o restante (5) e continua com fome
    assert eat(2, 11, 5) == [7, 0]


def test_c5_r1():
    # [R1/normal] Coelho sem carrots comidas, precisa de 3 e há 7 em estoque
    assert eat(0, 3, 7) == [3, 4]


def test_c6_r1():
    # [R1/normal] Já comeu bastante, precisa de pouco e há muito em estoque
    assert eat(100, 5, 200) == [105, 195]


def test_c7_r1():
    # [R1/normal] Necessidade zero: não come nada, o total e o estoque permanecem iguais
    assert eat(7, 0, 9) == [7, 9]


def test_c8_r1():
    # [R1/normal] Nada comido, nada necessário e nada em estoque
    assert eat(0, 0, 0) == [0, 0]


def test_c9_r1():
    # [R1/normal] Nenhuma carrot em estoque: não consegue comer nada e continua com fome
    assert eat(4, 5, 0) == [4, 0]


def test_c10_r1():
    # [R1/normal] Nenhuma carrot comida e estoque zero, precisando de algumas
    assert eat(0, 5, 0) == [0, 0]


def test_c11_r1():
    # [R1/normal] Necessidade igual ao estoque: come tudo e fica saciado
    assert eat(10, 7, 7) == [17, 0]


def test_c12_r1():
    # [R1/normal] Necessidade um a mais que o estoque: come tudo e continua com fome
    assert eat(10, 8, 7) == [17, 0]


def test_c13_r1():
    # [R1/normal] Necessidade um a menos que o estoque: come a necessidade e sobra 1
    assert eat(10, 6, 7) == [16, 1]


def test_c14_r1():
    # [R1/normal] Estoque sobra exatamente 1 após refeição completa
    assert eat(50, 50, 101) == [100, 51]


def test_c15_r1():
    # [R1/fronteira] Limite superior de number (1000) com necessidade e estoque zero
    assert eat(1000, 0, 0) == [1000, 0]


def test_c16_r1():
    # [R1/fronteira] Limite superior de need (1000) com estoque suficiente
    assert eat(0, 1000, 1000) == [1000, 0]


def test_c17_r1():
    # [R1/fronteira] Limite superior de remaining (1000) com necessidade menor que o estoque
    assert eat(0, 500, 1000) == [500, 500]


def test_c18_r1():
    # [R1/fronteira] Todos os valores no limite superior: estoque insuficiente, come tudo restante
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_c19_r1():
    # [R1/fronteira] Todos os valores no limite inferior zero
    assert eat(0, 0, 0) == [0, 0]


def test_c20_r1():
    # [R1/fronteira] Número imediatamente acima do zero (1), necessidade 1 e estoque 1
    assert eat(1, 1, 1) == [2, 0]


def test_c21_r1():
    # [R1/normal] Necessidade grande com estoque pequeno: come todo o estoque disponível
    assert eat(3, 900, 2) == [5, 0]


def test_c22_r1():
    # [R1/normal] Caso de valores variados: já comeu 250, precisa de 300, há 400 em estoque
    assert eat(250, 300, 400) == [550, 100]


def test_c23_r1():
    # [R1/invalida] Argumento number com tipo inválido (string), fora do contrato de inteiro
    with pytest.raises(TypeError):
        eat('5', 6, 10)


def test_c24_r1():
    # [R1/invalida] Argumento need com tipo inválido (None)
    with pytest.raises(TypeError):
        eat(5, None, 10)
