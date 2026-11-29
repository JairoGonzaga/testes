"""Testes gerados pela condição B2 (agente v2) para hef069_search."""

import math

import pytest

from alvo import search


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 2 aparece 2 vezes (>=2) e é o maior inteiro válido; 3 aparece 1 vez (<3)
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 3 aparece 3 vezes (>=3) e é o maior candidato válido; 4 aparece 3 vezes mas 3 vezes < 4
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhum inteiro satisfaz frequência >= valor (5 aparece 2 vezes, 4 aparece 3 vezes)
    assert search([5, 5, 4, 4, 4]) == -1


def test_c4_r1():
    # [R1/normal] Lista com um único elemento 1: frequência 1 >= valor 1, retorna 1
    assert search([1]) == 1


def test_c5_r1():
    # [R1/normal] Único elemento 2 com frequência 1 < 2: nenhum candidato válido, retorna -1
    assert search([2]) == -1


def test_c6_r1():
    # [R1/fronteira] Frequência exatamente igual ao valor (limite inferior de inclusão): 2 aparece exatamente 2 vezes
    assert search([2, 2]) == 2


def test_c7_r1():
    # [R1/fronteira] Frequência uma unidade abaixo do valor: 2 aparece 1 vez, não é válido
    assert search([2, 3, 3]) == -1


def test_c8_r1():
    # [R1/fronteira] Frequência uma unidade acima do valor: 2 aparece 3 vezes, é válido e é o único candidato
    assert search([2, 2, 2]) == 2


def test_c9_r1():
    # [R1/normal] Vários candidatos válidos: deve retornar o MAIOR (1 e 2 válidos, retorna 2)
    assert search([1, 2, 2]) == 2


def test_c10_r1():
    # [R1/normal] Candidato maior não válido, menor válido: 3 aparece 2 vezes (<3), 1 aparece 1 vez (válido)
    assert search([3, 3, 1]) == 1


def test_c11_r1():
    # [R1/normal] Ordem dos elementos não afeta o resultado (mesmo multiconjunto do exemplo 1, embaralhado)
    assert search([1, 3, 2, 1, 2, 4]) == 2


def test_c12_r1():
    # [R1/normal] Inteiro grande com frequência insuficiente, nenhum válido: 10 aparece 2 vezes
    assert search([10, 10]) == -1


def test_c13_r1():
    # [R1/normal] Inteiro grande com frequência suficiente: 10 aparece 10 vezes
    assert search([10, 10, 10, 10, 10, 10, 10, 10, 10, 10]) == 10


def test_c14_r1():
    # [R1/normal] Vários inteiros válidos, retorna o maior (1 aparece 1 vez, 4 aparece 4 vezes, 3 aparece 3 vezes)
    assert search([1, 4, 4, 4, 4, 3, 3, 3]) == 4


def test_c15_r1():
    # [R1/normal] Todos os elementos iguais com frequência menor que o valor: 6 aparece 3 vezes
    assert search([6, 6, 6]) == -1


def test_c16_r1():
    # [R1/normal] Apenas 1 é válido entre vários valores (1 aparece 1 vez; 2 aparece 1 vez; 3 aparece 2 vezes)
    assert search([1, 2, 3, 3]) == 1


def test_c17_r1():
    # [R1/normal] Duas ocorrências de 1 e nenhum outro candidato: 1 é válido, retorna 1
    assert search([1, 1]) == 1


def test_c18_r1():
    # [R1/normal] Candidatos válidos 2 e 3 com 3 maior: 2 aparece 2 vezes, 3 aparece 3 vezes, 4 aparece 2 vezes
    assert search([2, 2, 3, 3, 3, 4, 4]) == 3


def test_c19_r1():
    # [R1/normal] Lista com muitos elementos distintos todos de frequência 1: apenas 1 é válido
    assert search([1, 2, 3, 4, 5, 6, 7, 8, 9]) == 1


def test_c20_r1():
    # [R1/normal] Maior valor válido aparece exatamente no limite de frequência, com candidato maior inválido acima: 4 aparece 4 vezes, 5 aparece 4 vezes (<5)
    assert search([4, 4, 4, 4, 5, 5, 5, 5]) == 4


def test_c21_r1():
    # [R1/normal] Nenhum candidato válido com lista de inteiros repetidos acima das frequências: 2 aparece 1 vez, 3 aparece 2 vezes, 4 aparece 3 vezes
    assert search([2, 3, 3, 4, 4, 4]) == 4
