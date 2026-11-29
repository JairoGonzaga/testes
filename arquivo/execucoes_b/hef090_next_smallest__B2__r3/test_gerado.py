"""Testes gerados pela condição B2 (agente v2) para hef090_next_smallest."""

import math

import pytest

from alvo import next_smallest


def test_c1_r1():
    # [R1/normal] Lista crescente: retorna o 2º menor elemento (exemplo da regra)
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_c2_r1():
    # [R1/normal] Lista desordenada: o 2º menor é determinado pela ordenação, não pela posição (exemplo da regra)
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_c3_r1():
    # [R1/fronteira] Lista vazia não tem elemento: retorna None (exemplo da regra)
    assert next_smallest([]) == None


def test_c4_r1():
    # [R1/fronteira] Lista com dois elementos iguais: não há 2º menor distinto, retorna None (exemplo da regra)
    assert next_smallest([1, 1]) == None


def test_c5_r1():
    # [R1/fronteira] Lista com apenas um elemento: não existe 2º menor, retorna None
    assert next_smallest([7]) == None


def test_c6_r1():
    # [R1/fronteira] Lista com exatamente dois elementos distintos: retorna o maior deles, que é o 2º menor
    assert next_smallest([10, 3]) == 10


def test_c7_r1():
    # [R1/normal] Lista com dois elementos distintos em ordem crescente
    assert next_smallest([3, 10]) == 10


def test_c8_r1():
    # [R1/normal] Lista com números negativos: o 2º menor é determinado corretamente
    assert next_smallest([-5, -1, -3, 0]) == -3


def test_c9_r1():
    # [R1/normal] Lista com números negativos e positivos misturados
    assert next_smallest([4, -2, 7, 0, 9]) == 0


def test_c10_r1():
    # [R1/normal] Lista com zeros: o 2º menor é zero quando há um valor negativo
    assert next_smallest([0, -1, 5]) == 0


def test_c11_r1():
    # [R1/normal] Duplicatas do menor valor: o 2º menor distinto é retornado, não o duplicado
    assert next_smallest([1, 1, 2, 3]) == 2


def test_c12_r1():
    # [R1/normal] Duplicatas do menor valor com mais elementos distintos
    assert next_smallest([2, 2, 2, 5, 3]) == 3


def test_c13_r1():
    # [R1/fronteira] Lista com todos os elementos iguais e tamanho maior que dois: não há 2º menor, retorna None
    assert next_smallest([4, 4, 4, 4]) == None


def test_c14_r1():
    # [R1/normal] Lista em ordem decrescente
    assert next_smallest([9, 8, 7, 6]) == 7


def test_c15_r1():
    # [R1/normal] Lista com repetições espalhadas, o 2º menor distinto aparece no meio
    assert next_smallest([5, 3, 5, 3, 1, 1]) == 3


def test_c16_r1():
    # [R1/normal] Lista com apenas dois valores distintos repetidos: retorna o maior
    assert next_smallest([2, 8, 2, 8, 8]) == 8


def test_c17_r1():
    # [R1/normal] Lista com elementos grandes
    assert next_smallest([1000000, 999999, 500000]) == 999999


def test_c18_r1():
    # [R1/normal] Lista com um único valor não repetido seguido de dois valores iguais maiores
    assert next_smallest([1, 9, 9]) == 9


def test_c19_r1():
    # [R1/normal] Lista com o 2º menor no início da lista
    assert next_smallest([2, 1, 6, 8]) == 2


def test_c20_r1():
    # [R1/normal] Lista com o 2º menor no fim da lista
    assert next_smallest([6, 8, 1, 3]) == 3


def test_c21_r1():
    # [R1/normal] Lista com valor mínimo repetido em posições não adjacentes e outros valores
    assert next_smallest([0, 0, 0, 2, 0, 1]) == 1


def test_c22_r1():
    # [R1/invalida] Entrada None no lugar da lista: não é uma lista de inteiros válida
    with pytest.raises(TypeError):
        next_smallest(None)
