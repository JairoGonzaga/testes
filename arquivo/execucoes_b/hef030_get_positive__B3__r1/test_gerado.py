"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef030_get_positive."""

import math

import pytest

from alvo import get_positive


def test_c1_r1():
    # [R1/normal] Lista mista com negativos e positivos, como no exemplo da docstring
    r = get_positive([-1, 2, -4, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [2, 5, 6]


def test_c2_r1():
    # [R1/normal] Lista mista com zero e repetições, como no segundo exemplo da docstring
    r = get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    assert type(r).__name__ == 'list'
    assert r == [5, 3, 2, 3, 9, 123, 1]


def test_c3_r1():
    # [R1/normal] Lista somente com positivos: deve retornar todos, na mesma ordem
    r = get_positive([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c4_r1():
    # [R1/normal] Lista somente com negativos: deve retornar lista vazia
    r = get_positive([-1, -2, -3])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/normal] Lista vazia de entrada
    r = get_positive([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/fronteira] Lista contendo apenas zero: zero não é positivo
    r = get_positive([0])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/fronteira] Menor inteiro positivo (1) isolado
    r = get_positive([1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c8_r1():
    # [R1/fronteira] Menor inteiro negativo (-1) isolado
    r = get_positive([-1])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c9_r1():
    # [R1/fronteira] Limite entre negativo e positivo: -1, 0 e 1 juntos
    r = get_positive([-1, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c10_r1():
    # [R1/normal] Números repetidos positivos devem ser mantidos (sem deduplicação)
    r = get_positive([2, 2, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2]


def test_c11_r1():
    # [R1/normal] Positivos repetidos e negativos repetidos intercalados
    r = get_positive([3, -3, 3, -3, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 3]


def test_c12_r1():
    # [R1/normal] Preservação da ordem original dos positivos
    r = get_positive([9, -1, 4, -2, 7])
    assert type(r).__name__ == 'list'
    assert r == [9, 4, 7]


def test_c13_r1():
    # [R1/normal] Lista com apenas zeros
    r = get_positive([0, 0, 0])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/normal] Lista de um único positivo maior que um dígito
    r = get_positive([42])
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c15_r1():
    # [R1/normal] Lista de um único negativo maior em módulo
    r = get_positive([-42])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c16_r1():
    # [R1/normal] Positivos no início e no fim, negativos no meio
    r = get_positive([1, -1, -2, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c17_r1():
    # [R1/normal] Negativos no início e no fim, positivos no meio
    r = get_positive([-1, 5, 6, -2])
    assert type(r).__name__ == 'list'
    assert r == [5, 6]


def test_c18_r1():
    # [R1/normal] Lista com um zero entre positivos: zero é descartado
    r = get_positive([4, 0, 5])
    assert type(r).__name__ == 'list'
    assert r == [4, 5]


def test_c19_r1():
    # [R1/fronteira] Positivo e negativo de mesmo módulo (1 e -1) na mesma lista
    r = get_positive([1, -1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c20_r1():
    # [R1/normal] Lista longa de inteiros alternados pequenos
    r = get_positive([1, -2, 3, -4, 5, -6, 7, -8])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 5, 7]


def test_c21_r1():
    # [R1/normal] Entrada com positivos e negativos, verificando retorno de lista (tipo)
    r = get_positive([10, -10])
    assert type(r).__name__ == 'list'
    assert r == [10]


def test_c22_r1():
    # [R1/normal] Valores positivos grandes e negativos grandes misturados
    r = get_positive([1000, -1000, 999])
    assert type(r).__name__ == 'list'
    assert r == [1000, 999]


def test_c24_r1():
    # [R1/normal] Sequência crescente de positivos com um negativo no meio
    r = get_positive([1, 2, -3, 4, 5])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4, 5]
