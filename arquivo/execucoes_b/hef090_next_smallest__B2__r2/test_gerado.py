"""Testes gerados pela condição B2 (agente v2) para hef090_next_smallest."""

import math

import pytest

from alvo import next_smallest


def test_c1_r1():
    # [R1/normal] Lista crescente com 5 elementos retorna o 2o menor (2)
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_c2_r1():
    # [R1/normal] Lista desordenada retorna o 2o menor (2)
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_c3_r1():
    # [R1/fronteira] Lista vazia nao tem 2o menor: retorna None
    assert next_smallest([]) == None


def test_c4_r1():
    # [R1/fronteira] Duas ocorrencias do mesmo valor: nao ha 2o menor distinto, retorna None
    assert next_smallest([1, 1]) == None


def test_c5_r1():
    # [R1/fronteira] Lista com um unico elemento: retorna None
    assert next_smallest([7]) == None


def test_c6_r1():
    # [R1/fronteira] Lista com exatamente dois valores distintos: retorna o maior deles
    assert next_smallest([3, 9]) == 9


def test_c7_r1():
    # [R1/fronteira] Dois valores distintos em ordem decrescente: retorna o maior
    assert next_smallest([9, 3]) == 9


def test_c8_r1():
    # [R1/normal] Lista com todos os elementos iguais exceto um menor: nao ha 2o menor distinto do 1o
    assert next_smallest([2, 2, 2, 5]) == 5


def test_c9_r1():
    # [R1/normal] Duplicatas do menor valor sao ignoradas; o 2o menor distinto e retornado
    assert next_smallest([1, 1, 2, 3]) == 2


def test_c10_r1():
    # [R1/normal] Menor valor nao esta na primeira posicao; resultado independe da ordem
    assert next_smallest([10, 30, 20, 40]) == 20


def test_c11_r1():
    # [R1/normal] Numeros negativos: 2o menor distinto
    assert next_smallest([-5, -1, -3, 0]) == -3


def test_c12_r1():
    # [R1/normal] Mistura de negativos e positivos
    assert next_smallest([4, -2, 7, 0, -8]) == -2


def test_c13_r1():
    # [R1/normal] Zero como elemento envolvido na ordenacao
    assert next_smallest([0, 0, 1]) == 1


def test_c14_r1():
    # [R1/normal] Lista com elementos repetidos em varias posicoes; 2o menor distinto
    assert next_smallest([5, 3, 5, 3, 1, 1, 8]) == 3


def test_c15_r1():
    # [R1/normal] Lista com tres valores distintos repetidos; retorna o segundo distinto
    assert next_smallest([3, 3, 2, 2, 1, 1]) == 2


def test_c16_r1():
    # [R1/normal] Lista com grandes inteiros positivos
    assert next_smallest([1000000, 999999, 1000001]) == 1000000


def test_c17_r1():
    # [R1/normal] Lista com inteiros grandes alem de 64 bits
    assert next_smallest([10**30, 10**20, 10**25]) == 10**25


def test_c18_r1():
    # [R1/normal] Todos os elementos iguais: nao ha 2o menor, retorna None
    assert next_smallest([4, 4, 4, 4]) == None


def test_c19_r1():
    # [R1/normal] Lista com 2 valores distintos e muitas repeticoes do menor
    assert next_smallest([2, 2, 2, 2, 6]) == 6


def test_c20_r1():
    # [R1/normal] Lista com elementos fora de ordem e um unico valor maior que os demais
    assert next_smallest([100, 50, 75, 25, 60]) == 50


def test_c21_r1():
    # [R1/normal] Lista com dois valores distintos, o menor repetido varias vezes e o maior uma vez
    assert next_smallest([-1, -1, -1, 0]) == 0
