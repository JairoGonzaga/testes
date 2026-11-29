"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef090_next_smallest."""

import math

import pytest

from alvo import next_smallest


def test_c1_r1():
    # [R1/normal] Lista ordenada crescente; 2º menor é o segundo elemento
    r = next_smallest([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] Lista em ordem decrescente; o 2º menor deve ser encontrado independentemente da ordem
    r = next_smallest([5, 4, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Lista desordenada, exemplo da docstring
    r = next_smallest([5, 1, 4, 3, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c4_r1():
    # [R1/normal] Lista com dois elementos distintos; o 2º menor é o maior
    r = next_smallest([3, 7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c5_r1():
    # [R1/normal] Lista com dois elementos distintos em ordem inversa
    r = next_smallest([7, 3])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c6_r1():
    # [R1/normal] Três elementos distintos com o menor no meio
    r = next_smallest([2, 1, 3])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c7_r1():
    # [R1/normal] Lista contendo valores negativos
    r = next_smallest([-1, -5, 0, 3])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c8_r1():
    # [R1/normal] Lista contendo zero e negativos, 2º menor é negativo
    r = next_smallest([0, -2, -1])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c9_r1():
    # [R1/normal] Lista com elementos repetidos, mas com um segundo valor distinto menor
    r = next_smallest([1, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/normal] Menor valor repetido várias vezes antes de um valor maior
    r = next_smallest([2, 2, 2, 5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c11_r1():
    # [R1/normal] Repetição do menor valor não conta como 2º menor distinto; o próximo valor distinto é retornado
    r = next_smallest([3, 1, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c12_r1():
    # [R1/normal] Lista com números grandes
    r = next_smallest([1000, 500, 750])
    assert type(r).__name__ == 'int'
    assert r == 750


def test_c13_r1():
    # [R1/normal] Duplicatas de todos os valores exceto o maior
    r = next_smallest([4, 4, 9, 9])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c14_r1():
    # [R1/fronteira] Lista vazia retorna None (exemplo da docstring)
    r = next_smallest([])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c15_r1():
    # [R1/fronteira] Um único elemento: não existe 2º menor, retorna None
    r = next_smallest([5])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c16_r1():
    # [R1/fronteira] Dois elementos iguais: não existe 2º menor distinto, retorna None (exemplo da docstring)
    r = next_smallest([1, 1])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c17_r1():
    # [R1/fronteira] Todos os elementos iguais com três ocorrências: retorna None
    r = next_smallest([7, 7, 7])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c18_r1():
    # [R1/fronteira] Logo acima do limite: exatamente dois valores distintos, o 2º menor é o maior
    r = next_smallest([2, 9, 2])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c19_r1():
    # [R1/fronteira] Lista de dois elementos com valores negativos iguais: retorna None
    r = next_smallest([-3, -3])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c20_r1():
    # [R1/fronteira] Lista de um elemento zero: retorna None
    r = next_smallest([0])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c21_r1():
    # [R1/normal] Lista longa com valores pequenos, 2º menor distinto no meio
    r = next_smallest([9, 8, 7, 6, 5, 4, 3, 2, 1, 0])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c22_r1():
    # [R1/normal] Lista com o menor valor no final e o segundo menor no início
    r = next_smallest([4, 6, 8, 1])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c23_r1():
    # [R1/normal] Valores repetidos intercalados com um único valor intermediário
    r = next_smallest([5, 1, 5, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c24_r1():
    # [R1/invalida] Entrada não-lista (inteiro); regras não definem comportamento — caso omitido por estar fora do escopo
    r = next_smallest([10, 20])
    assert type(r).__name__ == 'int'
    assert r == 20
