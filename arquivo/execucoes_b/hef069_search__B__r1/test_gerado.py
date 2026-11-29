"""Testes gerados pela condição B (agente) para hef069_search."""

import math

import pytest

from alvo import search


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 2 aparece 2 vezes (>= 2) e é o maior inteiro que satisfaz a condição; 3 aparece 1 vez (<3), 4 aparece 0 vezes
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 3 aparece 3 vezes (>= 3) e é o maior inteiro válido; 4 aparece 3 vezes mas 4 > 3 frequências, portanto não qualifica
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhum inteiro tem frequência >= ao próprio valor, retorna -1
    assert search([5, 5, 4, 4, 4]) == -1


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento 1: frequência 1 >= valor 1, retorno 1
    assert search([1]) == 1


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento 2: frequência 1 < valor 2, nenhum valor qualifica, retorna -1
    assert search([2]) == -1


def test_c6_r1():
    # [R1/fronteira] Valor exatamente igual à frequência: 3 aparece 3 vezes, retorno 3
    assert search([3, 3, 3]) == 3


def test_c7_r1():
    # [R1/fronteira] Valor igual à frequência menos um: 3 aparece 2 vezes, não qualifica, retorna -1
    assert search([3, 3]) == -1


def test_c8_r1():
    # [R1/normal] Entre vários candidatos válidos, retorna o maior: 1 e 2 e 3 qualificam, o maior é 3
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_c9_r1():
    # [R1/normal] Apenas o valor 1 qualifica (frequência 1), retorna 1
    assert search([7, 7, 7, 7, 7, 7, 7, 1]) == 1


def test_c10_r1():
    # [R1/normal] Lista com muitos repetidos de valor 1 e demais valores sem frequência suficiente: 1 aparece várias vezes e qualifica
    assert search([1, 1, 1, 9, 9]) == 1


def test_c11_r1():
    # [R1/normal] Valor maior que zero é exigido: sem inteiros positivos qualificados (0 não é considerado), retorna -1 nas listas de valores altos sem repetição suficiente
    assert search([10, 20, 30]) == -1


def test_c12_r1():
    # [R1/normal] Ordem dos elementos não altera o resultado: mesmo multiconjunto do exemplo 1 em ordem diferente
    assert search([1, 3, 2, 1, 2, 4]) == 2


def test_c13_r1():
    # [R1/fronteira] Lista com valor 2 aparecendo exatamente 2 vezes e valor 1 também presente: maior qualificado é 2
    assert search([2, 2, 1]) == 2
