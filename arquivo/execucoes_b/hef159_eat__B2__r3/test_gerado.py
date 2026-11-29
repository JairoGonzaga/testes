"""Testes gerados pela condição B2 (agente v2) para hef159_eat."""

import math

import pytest

from alvo import eat


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: eat(5, 6, 10) -> [11, 4]
    assert eat(5, 6, 10) == [11, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: eat(4, 8, 9) -> [12, 1]
    assert eat(4, 8, 9) == [12, 1]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: eat(1, 10, 10) -> [11, 0]
    assert eat(1, 10, 10) == [11, 0]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com estoque insuficiente: eat(2, 11, 5) -> [7, 0]
    assert eat(2, 11, 5) == [7, 0]


def test_c5_r1():
    # [R1/normal] Estoque suficiente com sobra: come exatamente 'need' e sobra o restante
    assert eat(3, 2, 10) == [5, 8]


def test_c6_r1():
    # [R1/normal] Já comeu o suficiente e precisa de zero: nada é consumido
    assert eat(7, 0, 4) == [7, 4]


def test_c7_r1():
    # [R1/normal] Nenhuma cenoura comida até agora, precisa de algumas, estoque suficiente
    assert eat(0, 3, 5) == [3, 2]


def test_c8_r1():
    # [R1/normal] Estoque zero com necessidade positiva: nada é comido e nada sobra
    assert eat(4, 3, 0) == [4, 0]


def test_c9_r1():
    # [R1/normal] Necessidade zero e estoque zero: nada muda
    assert eat(6, 0, 0) == [6, 0]


def test_c10_r1():
    # [R1/normal] Estoque insuficiente por pouco: come todo o estoque restante
    assert eat(10, 5, 4) == [14, 0]


def test_c11_r1():
    # [R1/normal] Estoque muito menor que a necessidade: come tudo e continua com fome
    assert eat(0, 100, 1) == [1, 0]


def test_c12_r1():
    # [R1/normal] Valores médios sem limite de estoque atingido
    assert eat(100, 200, 500) == [300, 400]


def test_c13_r1():
    # [R1/normal] Necessidade exatamente igual ao estoque: sobra zero sem fome
    assert eat(2, 5, 5) == [7, 0]


def test_c14_r1():
    # [R1/fronteira] Limite inferior de todas as variáveis (0, 0, 0)
    assert eat(0, 0, 0) == [0, 0]


def test_c15_r1():
    # [R1/fronteira] Limite superior de number, need e remaining (1000, 1000, 1000): estoque insuficiente nenhum, come 1000 e sobra zero
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_c16_r1():
    # [R1/fronteira] number no limite superior com need zero e estoque máximo
    assert eat(1000, 0, 1000) == [1000, 1000]


def test_c17_r1():
    # [R1/fronteira] need no limite superior com estoque suficiente e number zero
    assert eat(0, 1000, 1000) == [1000, 0]


def test_c18_r1():
    # [R1/fronteira] remaining no limite superior com need maior: come todo o estoque de 1000 e continua com fome
    assert eat(0, 1000, 999) == [999, 0]


def test_c19_r1():
    # [R1/fronteira] Estoque exatamente igual a need-1 (um a menos que suficiente): come todo o estoque
    assert eat(5, 4, 3) == [8, 0]


def test_c20_r1():
    # [R1/fronteira] Estoque exatamente igual a need (limite de suficiência): sobra zero e come exatamente need
    assert eat(5, 4, 4) == [9, 0]


def test_c21_r1():
    # [R1/fronteira] Estoque exatamente igual a need+1: sobra exatamente um
    assert eat(5, 4, 5) == [9, 1]


def test_c22_r1():
    # [R1/invalida] number fora do domínio (abaixo de 0): as regras não definem o comportamento, espera-se rejeição via exceção
    with pytest.raises(ValueError):
        eat(-1, 3, 5)


def test_c23_r1():
    # [R1/invalida] need acima de 1000: fora da restrição de entrada
    with pytest.raises(ValueError):
        eat(0, 1001, 5)


def test_c24_r1():
    # [R1/invalida] remaining negativo: fora da restrição de entrada
    with pytest.raises(ValueError):
        eat(0, 3, -1)
