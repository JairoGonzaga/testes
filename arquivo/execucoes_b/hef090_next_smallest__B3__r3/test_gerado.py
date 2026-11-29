"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef090_next_smallest."""

import math

import pytest

from alvo import next_smallest


def test_c1_r1():
    # [R1/normal] Lista ordenada crescente; deve retornar o 2º menor (segundo elemento)
    r = next_smallest([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] Lista desordenada; o 2º menor deve ser encontrado independentemente da ordem
    r = next_smallest([5, 1, 4, 3, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Lista de dois elementos distintos; retorna o maior deles, que é o 2º menor
    r = next_smallest([3, 7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c4_r1():
    # [R1/normal] Lista com números negativos misturados
    r = next_smallest([-5, -1, -3, 0])
    assert type(r).__name__ == 'int'
    assert r == -3


def test_c5_r1():
    # [R1/normal] Lista com elementos repetidos, mas com ao menos dois valores distintos
    r = next_smallest([2, 2, 3, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c6_r1():
    # [R1/normal] Lista ordenada decrescente
    r = next_smallest([9, 7, 5, 3])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c7_r1():
    # [R1/normal] Lista de três elementos, valores distintos fora de ordem
    r = next_smallest([10, 30, 20])
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c8_r1():
    # [R1/normal] Menor valor aparece no meio; o 2º menor deve ser retornado corretamente
    r = next_smallest([4, 0, 6, 8])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c9_r1():
    # [R1/normal] Zero como um dos valores da lista
    r = next_smallest([0, 5, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/normal] Muitos elementos repetidos do menor valor antes do segundo menor distinto
    r = next_smallest([1, 1, 1, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c11_r1():
    # [R1/normal] Números grandes e pequenos misturados
    r = next_smallest([100, 2, 50, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c12_r1():
    # [R1/fronteira] Lista vazia: não existe 2º menor, deve retornar None
    r = next_smallest([])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c13_r1():
    # [R1/fronteira] Lista com um único elemento: não existe 2º menor, deve retornar None
    r = next_smallest([7])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c14_r1():
    # [R1/fronteira] Dois elementos iguais: não há 2º menor distinto, deve retornar None
    r = next_smallest([1, 1])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c15_r1():
    # [R1/fronteira] Vários elementos todos iguais: deve retornar None
    r = next_smallest([4, 4, 4, 4])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c16_r1():
    # [R1/fronteira] Limite inferior do caso válido: exatamente dois valores distintos, sendo o 2º menor o maior
    r = next_smallest([2, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c17_r1():
    # [R1/fronteira] Um valor repetido e um valor distinto: o 2º menor distinto existe
    r = next_smallest([1, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/fronteira] Valor igual ao mínimo repetido antes do 2º menor distinto (lado 'com' do limite de unicidade)
    r = next_smallest([3, 3, 3, 8])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c19_r1():
    # [R1/fronteira] Lista com apenas negativos iguais: deve retornar None
    r = next_smallest([-2, -2])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c20_r1():
    # [R1/fronteira] Lista com apenas zeros: deve retornar None
    r = next_smallest([0, 0, 0])
    assert type(r).__name__ == 'NoneType'
    assert r == None
