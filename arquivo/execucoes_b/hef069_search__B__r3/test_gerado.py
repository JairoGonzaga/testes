"""Testes gerados pela condição B (agente) para hef069_search."""

import math

import pytest

from alvo import search


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 2 aparece 2 vezes (>= 2) e é o maior inteiro que satisfaz a condição; 3 aparece 1 vez (<3), 4 aparece 0 vezes
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 3 aparece 3 vezes (>= 3) e é o maior inteiro que satisfaz a condição; 4 aparece 3 vezes mas 4 > 3 não tem frequência suficiente
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhum inteiro positivo tem frequência >= seu valor, deve retornar -1
    assert search([5, 5, 4, 4, 4]) == -1


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento 1: frequência de 1 é 1 >= 1, deve retornar 1
    assert search([1]) == 1


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento 2: frequência de 2 é 1 < 2, nenhum valor satisfaz a condição, deve retornar -1
    assert search([2]) == -1


def test_c6_r1():
    # [R1/fronteira] Frequência exatamente igual ao valor (limite de igualdade): 3 aparece exatamente 3 vezes e deve ser aceito
    assert search([3, 3, 3]) == 3


def test_c7_r1():
    # [R1/fronteira] Frequência uma unidade abaixo do valor: 3 aparece 2 vezes (< 3), deve retornar -1
    assert search([3, 3]) == -1


def test_c8_r1():
    # [R1/normal] Vários candidatos válidos: 1, 2 e 3 satisfazem a condição; deve retornar o maior (3)
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_c9_r1():
    # [R1/normal] Maior inteiro válido não é o primeiro da lista: deve retornar 2 mesmo estando no meio
    assert search([7, 2, 2, 9]) == 2


def test_c10_r1():
    # [R1/normal] Apenas o valor 1 com frequência suficiente em lista com muitos elementos distintos
    assert search([1, 2, 3, 4, 5, 1]) == 1


def test_c11_r1():
    # [R1/normal] Lista com repetições de vários valores onde o maior válido é 4 (frequência 4)
    assert search([4, 4, 4, 4, 1, 2, 2]) == 4
