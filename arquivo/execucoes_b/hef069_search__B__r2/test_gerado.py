"""Testes gerados pela condição B (agente) para hef069_search."""

import math

import pytest

from alvo import search


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 2 aparece 2 vezes (>= 2), é o maior inteiro que satisfaz a condição
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 3 aparece 3 vezes (>= 3) e é o maior candidato válido
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhum inteiro tem frequência >= seu valor, retorna -1
    assert search([5, 5, 4, 4, 4]) == -1


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento 1: frequência 1 >= valor 1, retorna 1
    assert search([1]) == 1


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento 2: frequência 1 < valor 2, nenhum candidato válido, retorna -1
    assert search([2]) == -1


def test_c6_r1():
    # [R1/fronteira] Frequência exatamente igual ao valor (2 aparece 2 vezes) deve ser aceita
    assert search([2, 2]) == 2


def test_c7_r1():
    # [R1/fronteira] Frequência uma unidade abaixo do valor (3 aparece 2 vezes) deve ser rejeitada, retorna -1
    assert search([3, 3]) == -1


def test_c8_r1():
    # [R1/normal] Quando há vários candidatos válidos, retorna o maior deles (3 e 1 são válidos, retorna 3)
    assert search([1, 3, 3, 3, 1]) == 3


def test_c9_r1():
    # [R1/normal] Inteiros maiores que a frequência não são válidos; o único válido é 1
    assert search([1, 4, 4, 4]) == 1


def test_c10_r1():
    # [R1/normal] Lista com todos os elementos iguais a 1 com muitas repetições retorna 1
    assert search([1, 1, 1, 1, 1]) == 1
