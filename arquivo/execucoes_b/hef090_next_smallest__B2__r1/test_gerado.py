"""Testes gerados pela condição B2 (agente v2) para hef090_next_smallest."""

import math

import pytest

from alvo import next_smallest


def test_c1_r1():
    # [R1/normal] Lista em ordem crescente: o 2º menor é o segundo elemento
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_c2_r1():
    # [R1/normal] Lista em ordem decrescente: o 2º menor é encontrado independentemente da ordem
    assert next_smallest([5, 4, 3, 2, 1]) == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com ordem embaralhada
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_c4_r1():
    # [R1/normal] Menor elemento no início e 2º menor no meio
    assert next_smallest([1, 8, 3, 9]) == 3


def test_c5_r1():
    # [R1/normal] Menor elemento no fim e 2º menor no início
    assert next_smallest([7, 9, 8, 0]) == 7


def test_c6_r1():
    # [R1/normal] Valores negativos são comparados corretamente
    assert next_smallest([-5, -1, -10, 0]) == -5


def test_c7_r1():
    # [R1/normal] Lista mista com negativos e positivos
    assert next_smallest([3, -2, 7, -8, 0]) == -2


def test_c8_r1():
    # [R1/normal] Lista com dois elementos distintos retorna o maior dos dois
    assert next_smallest([10, 3]) == 10


def test_c9_r1():
    # [R1/normal] Lista de três elementos distintos fora de ordem
    assert next_smallest([30, 10, 20]) == 20


def test_c10_r1():
    # [R1/normal] Duplicatas do menor valor: o 2º menor distinto deve ser retornado
    assert next_smallest([1, 1, 2]) == 2


def test_c11_r1():
    # [R1/normal] Duplicatas no meio da lista sem afetar o 2º menor distinto
    assert next_smallest([4, 2, 2, 5, 2]) == 4


def test_c12_r1():
    # [R1/normal] Lista com elementos repetidos onde o 2º menor distinto é o próprio valor repetido de maior ocorrência
    assert next_smallest([3, 3, 3, 1, 1]) == 3


def test_c13_r1():
    # [R1/normal] Zero como menor elemento e 2º menor positivo
    assert next_smallest([0, 5, 2]) == 2


def test_c14_r1():
    # [R1/normal] Lista com números grandes
    assert next_smallest([1000000, 999999, 1000001]) == 1000000


def test_c15_r1():
    # [R1/fronteira] Limite mínimo de elementos distintos: exatamente dois distintos retornam o maior
    assert next_smallest([2, 1]) == 2


def test_c16_r1():
    # [R1/fronteira] Limite logo abaixo: lista com um único valor distinto repetido retorna None
    assert next_smallest([1, 1, 1, 1]) == None


def test_c17_r1():
    # [R1/fronteira] Limite de tamanho: lista com apenas um elemento não possui 2º menor
    assert next_smallest([5]) == None


def test_c18_r1():
    # [R1/fronteira] Lista vazia não possui 2º menor
    assert next_smallest([]) == None


def test_c19_r1():
    # [R1/fronteira] Dois elementos iguais não possuem 2º menor
    assert next_smallest([1, 1]) == None


def test_c20_r1():
    # [R1/fronteira] Vários elementos iguais a um mesmo valor não possuem 2º menor
    assert next_smallest([7, 7, 7, 7, 7]) == None


def test_c21_r1():
    # [R1/normal] Lista com um valor repetido e um distinto: o 2º menor distinto é o maior dos dois
    assert next_smallest([9, 9, 4, 4]) == 9


def test_c22_r1():
    # [R1/normal] Lista longa em ordem aleatória
    assert next_smallest([15, 3, 42, 8, 1, 27, 6, 0, 19]) == 1


def test_c23_r1():
    # [R1/invalida] Entrada None não é uma lista de inteiros válida
    with pytest.raises(TypeError):
        next_smallest(None)
