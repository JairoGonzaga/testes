"""Testes gerados pela condição B2 (agente v2) para hef069_search."""

import math

import pytest

from alvo import search


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: 2 aparece 2 vezes (>= 2) e é o maior inteiro válido
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: 3 aparece 3 vezes (>= 3) e é o maior inteiro válido
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: nenhum inteiro satisfaz frequência >= valor, retorna -1
    assert search([5, 5, 4, 4, 4]) == -1


def test_c4_r1():
    # [R1/normal] Lista com um único elemento 1: frequência 1 >= valor 1, retorna 1
    assert search([1]) == 1


def test_c5_r1():
    # [R1/normal] Único elemento 2: frequência 1 < 2, nenhum válido, retorna -1
    assert search([2]) == -1


def test_c6_r1():
    # [R1/fronteira] Valor 2 aparece exatamente 2 vezes (limite igual): deve ser aceito
    assert search([2, 2]) == 2


def test_c7_r1():
    # [R1/fronteira] Valor 2 aparece 1 vez (abaixo do limite): deve ser rejeitado, retorna -1
    assert search([2, 3]) == -1


def test_c8_r1():
    # [R1/fronteira] Valor 3 aparece 2 vezes (abaixo de 3): rejeitado; 1 aparece 1 vez (válido): retorna 1
    assert search([3, 3, 1]) == 1


def test_c9_r1():
    # [R1/fronteira] Valor 3 aparece exatamente 3 vezes (limite igual): aceito
    assert search([3, 3, 3]) == 3


def test_c10_r1():
    # [R1/normal] Deve retornar o MAIOR inteiro válido: 1 e 3 são válidos, retorna 3
    assert search([1, 3, 3, 3, 1]) == 3


def test_c11_r1():
    # [R1/normal] Vários válidos com ordem de entrada invertida: maior válido é 2
    assert search([2, 2, 1]) == 2


def test_c12_r1():
    # [R1/normal] Maior valor presente é inválido (4 aparece 1 vez), o maior válido é 2
    assert search([4, 2, 2]) == 2


def test_c13_r1():
    # [R1/normal] Todos os elementos são 1 repetidos: 1 é válido, retorna 1
    assert search([1, 1, 1, 1, 1]) == 1


def test_c14_r1():
    # [R1/normal] Valor 4 aparece 4 vezes (limite igual), é o maior válido
    assert search([4, 4, 4, 4]) == 4


def test_c15_r1():
    # [R1/fronteira] Valor 4 aparece 3 vezes (abaixo do limite): inválido; sem outros válidos, retorna -1
    assert search([4, 4, 4]) == -1


def test_c16_r1():
    # [R1/normal] Lista com muitos valores distintos todos com frequência 1: só o 1 é válido, retorna 1
    assert search([5, 6, 7, 1, 8, 9]) == 1


def test_c17_r1():
    # [R1/normal] Valores grandes com frequências insuficientes: nenhum válido, retorna -1
    assert search([10, 10, 20, 20, 30]) == -1


def test_c18_r1():
    # [R1/normal] Mistura: 5 aparece 5 vezes (válido, maior), 2 aparece 2 vezes (válido), retorna 5
    assert search([5, 5, 5, 5, 5, 2, 2]) == 5


def test_c19_r1():
    # [R1/normal] Lista com repetição de 2 e 3 em posições separadas: 3 é válido (3 vezes), retorna 3
    assert search([3, 2, 3, 2, 3]) == 3


def test_c20_r1():
    # [R1/fronteira] Único elemento 0 não é positivo: o enunciado exige inteiros positivos; caso de borda fora da definição de valor válido (0 não é maior que zero), deve não ser retornado, resultado -1
    assert search([0]) == -1


def test_c21_r1():
    # [R1/normal] Valor 1 com frequência 1 e valor 2 com frequência 1: só 1 é válido, retorna 1
    assert search([1, 2]) == 1


def test_c22_r1():
    # [R1/normal] Lista de elementos repetidos onde 2 é o único válido com frequência exata 2 entre outros inválidos: retorna 2
    assert search([2, 2, 6, 7, 7, 7, 8]) == 2
