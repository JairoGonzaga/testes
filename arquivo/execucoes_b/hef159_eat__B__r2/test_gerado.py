"""Testes gerados pela condição B (agente) para hef159_eat."""

import math

import pytest

from alvo import eat


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: come 6 com 10 disponíveis (5 já comidas), sobram 4
    assert eat(5, 6, 10) == [11, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: come 8 com 9 disponíveis (4 já comidas), sobra 1
    assert eat(4, 8, 9) == [12, 1]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: come 10 com 10 disponíveis (1 já comida), sobram 0
    assert eat(1, 10, 10) == [11, 0]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: faltam carrots, come todas as 5 disponíveis (2 já comidas), continua com fome e sobram 0
    assert eat(2, 11, 5) == [7, 0]


def test_c5_r1():
    # [R1/fronteira] Necessidade zero: nenhuma carrot é comida, total e restantes permanecem inalterados
    assert eat(3, 0, 7) == [3, 7]


def test_c6_r1():
    # [R1/fronteira] Nada comido e nada necessário com estoque vazio: resultado [0, 0]
    assert eat(0, 0, 0) == [0, 0]


def test_c7_r1():
    # [R1/fronteira] Estoque zero com necessidade positiva: come zero carrots, continua com fome
    assert eat(4, 5, 0) == [4, 0]


def test_c8_r1():
    # [R1/fronteira] Necessidade exatamente igual ao estoque: come tudo e sacia a fome, sobram 0
    assert eat(0, 10, 10) == [10, 0]


def test_c9_r1():
    # [R1/fronteira] Necessidade uma unidade maior que o estoque: come todo o estoque e sobram 0
    assert eat(0, 11, 10) == [10, 0]


def test_c10_r1():
    # [R1/fronteira] Necessidade uma unidade menor que o estoque: come a necessidade e sobra 1
    assert eat(0, 9, 10) == [9, 1]


def test_c11_r1():
    # [R1/fronteira] Valores máximos permitidos (1000) com estoque suficiente
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_c12_r1():
    # [R1/fronteira] Valores máximos com estoque insuficiente: come todo o estoque
    assert eat(0, 1000, 1000) == [1000, 0]


def test_c13_r1():
    # [R1/fronteira] Valores mínimos (todos zero) com estoque máximo: nada é comido
    assert eat(0, 0, 1000) == [0, 1000]


def test_c14_r1():
    # [R1/normal] Entrada com argumentos nomeados, conferindo a ordem number, need, remaining
    assert eat(number=5, need=6, remaining=10) == [11, 4]


def test_c15_r1():
    # [R1/invalida] Número de carrots já comidas acima do limite máximo 1000 (fora das restrições)
    with pytest.raises(ValueError):
        eat(1001, 0, 0)


def test_c16_r1():
    # [R1/invalida] Necessidade acima do limite máximo 1000 (fora das restrições)
    with pytest.raises(ValueError):
        eat(0, 1001, 0)


def test_c17_r1():
    # [R1/invalida] Estoque acima do limite máximo 1000 (fora das restrições)
    with pytest.raises(ValueError):
        eat(0, 0, 1001)


def test_c18_r1():
    # [R1/invalida] Número negativo de carrots comidas (fora das restrições)
    with pytest.raises(ValueError):
        eat(-1, 0, 0)


def test_c19_r1():
    # [R1/invalida] Necessidade negativa (fora das restrições)
    with pytest.raises(ValueError):
        eat(0, -1, 0)


def test_c20_r1():
    # [R1/invalida] Estoque negativo (fora das restrições)
    with pytest.raises(ValueError):
        eat(0, 0, -1)
