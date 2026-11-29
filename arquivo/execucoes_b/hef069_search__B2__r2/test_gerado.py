"""Testes gerados pela condição B2 (agente v2) para hef069_search."""

import math

import pytest

from alvo import search


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 2 aparece 2 vezes (freq >= 2), 3 aparece 1 vez, 4 aparece 1 vez, 1 aparece 2 vezes (freq 2 >= 1); maior candidato válido é 2
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 3 aparece 3 vezes (freq >= 3), 4 aparece 3 vezes mas 4 > 3 não é válido por frequência; resposta 3
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 5 aparece 2 vezes (<5), 4 aparece 3 vezes (<4); nenhum valor satisfaz, retorna -1
    assert search([5, 5, 4, 4, 4]) == -1


def test_c4_r1():
    # [R1/normal] Lista com um único elemento 1: freq 1 >= 1, retorna 1
    assert search([1]) == 1


def test_c5_r1():
    # [R1/normal] Lista com um único elemento 2: freq 1 < 2, nenhum valor válido, retorna -1
    assert search([2]) == -1


def test_c6_r1():
    # [R1/fronteira] Valor 2 com frequência exatamente 2 (limite inferior de igualdade): retorna 2
    assert search([2, 2]) == 2


def test_c7_r1():
    # [R1/fronteira] Valor 2 com frequência 1 (um abaixo do limite): retorna -1
    assert search([2, 3]) == -1


def test_c8_r1():
    # [R1/fronteira] Valor 3 com frequência exatamente 3: retorna 3
    assert search([3, 3, 3]) == 3


def test_c9_r1():
    # [R1/fronteira] Valor 3 com frequência 2 (um abaixo do limite): retorna -1
    assert search([3, 3]) == -1


def test_c10_r1():
    # [R1/normal] Vários valores válidos; deve retornar o MAIOR deles. 1 (freq 1), 2 (freq 2) e 3 (freq 3) são válidos; retorna 3
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_c11_r1():
    # [R1/normal] Apenas o maior valor válido deve ser escolhido, mesmo que um menor também seja válido: 1 e 2 são válidos, retorna 2
    assert search([1, 2, 2]) == 2


def test_c12_r1():
    # [R1/normal] Frequência maior que o valor não invalida o valor: 1 aparece 5 vezes (>= 1), retorna 1
    assert search([1, 1, 1, 1, 1]) == 1


def test_c13_r1():
    # [R1/normal] Valor 4 com frequência 5 (>=4) e valor 1 válido; retorna 4 (o maior válido)
    assert search([4, 4, 4, 4, 4, 1]) == 4


def test_c14_r1():
    # [R1/normal] Lista com elementos repetidos onde nenhum valor atinge sua frequência: 2 aparece 1 vez, 3 aparece 2 vezes, 4 aparece 1 vez, 5 aparece 2 vezes; retorna -1
    assert search([2, 3, 3, 4, 5, 5]) == -1


def test_c15_r1():
    # [R1/normal] Ordem dos elementos não importa: mesma distribuição de frequências do exemplo 1 em ordem diferente, retorna 2
    assert search([1, 3, 2, 1, 2, 2]) == 2


def test_c16_r1():
    # [R1/normal] Valor grande com frequência suficiente: 10 aparece 10 vezes, retorna 10
    assert search([10, 10, 10, 10, 10, 10, 10, 10, 10, 10]) == 10


def test_c17_r1():
    # [R1/normal] Valor grande sem frequência suficiente: 10 aparece 9 vezes, nenhum outro válido, retorna -1
    assert search([10, 10, 10, 10, 10, 10, 10, 10, 10]) == -1


def test_c18_r1():
    # [R1/normal] Todos os elementos iguais a 1 com frequência alta; retorna 1
    assert search([1, 1, 1]) == 1


def test_c19_r1():
    # [R1/normal] Elemento 1 é válido mesmo com outros valores inválidos ao redor: 1 (freq 1), 2 (freq 1), 3 (freq 1); apenas 1 é válido, retorna 1
    assert search([3, 2, 1]) == 1


def test_c20_r1():
    # [R1/normal] Combinação: 3 (freq 4, válido) e 2 (freq 2, válido) e 5 (freq 2, inválido); retorna 3
    assert search([5, 5, 3, 3, 3, 3, 2, 2]) == 3
