"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef104_unique_digits."""

import math

import pytest

from alvo import unique_digits


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mistura de números com e sem dígitos pares, deve retornar ordenado sem os que têm par
    r = unique_digits([15, 33, 1422, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 15, 33]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos contêm dígito par, resultado vazio
    r = unique_digits([152, 323, 1422, 10])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c3_r1():
    # [R1/normal] Lista com um único elemento sem dígito par
    r = unique_digits([7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c4_r1():
    # [R1/normal] Lista com um único elemento com dígito par
    r = unique_digits([4])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia
    r = unique_digits([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/normal] Todos os elementos sem dígito par, precisa ordenar crescente
    r = unique_digits([99, 1, 37, 5])
    assert type(r).__name__ == 'list'
    assert r == [1, 5, 37, 99]


def test_c7_r1():
    # [R1/normal] Elementos repetidos sem dígito par devem ser mantidos e ordenados
    r = unique_digits([11, 11, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 11, 11]


def test_c8_r1():
    # [R1/normal] Ordem original desordenada deve virar ordem crescente
    r = unique_digits([35, 13, 5, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 5, 13, 35]


def test_c9_r1():
    # [R1/normal] Número com zero (dígito par) deve ser excluído
    r = unique_digits([10, 15])
    assert type(r).__name__ == 'list'
    assert r == [15]


def test_c10_r1():
    # [R1/normal] Número 0 isolado tem dígito par e deve ser excluído
    r = unique_digits([0, 1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c11_r1():
    # [R1/normal] Número com dígito par apenas no meio deve ser excluído
    r = unique_digits([131, 135, 139])
    assert type(r).__name__ == 'list'
    assert r == [131, 135, 139]


def test_c12_r1():
    # [R1/normal] Número com dígito par apenas no último dígito deve ser excluído
    r = unique_digits([13, 15, 17])
    assert type(r).__name__ == 'list'
    assert r == [13, 15, 17]


def test_c13_r1():
    # [R1/fronteira] Dígito 1 é o menor ímpar: deve ser aceito
    r = unique_digits([1, 2])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c14_r1():
    # [R1/fronteira] Dígito 2 é o menor par: número 2 deve ser excluído
    r = unique_digits([2, 3])
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c15_r1():
    # [R1/fronteira] Dígito 9 é o maior ímpar: 9 deve ser aceito
    r = unique_digits([9, 8])
    assert type(r).__name__ == 'list'
    assert r == [9]


def test_c16_r1():
    # [R1/fronteira] Dígito 8 é o maior par: 8 deve ser excluído
    r = unique_digits([8, 9])
    assert type(r).__name__ == 'list'
    assert r == [9]


def test_c17_r1():
    # [R1/fronteira] Número 11 (todos ímpares, dois dígitos) deve ser aceito; 12 deve ser excluído
    r = unique_digits([11, 12])
    assert type(r).__name__ == 'list'
    assert r == [11]


def test_c18_r1():
    # [R1/fronteira] Número 1 de um dígito ímpar no limite inferior de positivos
    r = unique_digits([1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c19_r1():
    # [R1/normal] Números grandes apenas com dígitos ímpares devem ser aceitos
    r = unique_digits([1357, 9913])
    assert type(r).__name__ == 'list'
    assert r == [1357, 9913]


def test_c20_r1():
    # [R1/normal] Números grandes com algum dígito par devem ser excluídos
    r = unique_digits([1357, 9914, 3579])
    assert type(r).__name__ == 'list'
    assert r == [1357, 3579]


def test_c21_r1():
    # [R1/normal] Mistura de aceitos e excluídos, ordem crescente no resultado
    r = unique_digits([51, 20, 7, 64, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 7, 51]


def test_c22_r1():
    # [R1/normal] Lista com apenas um número de dígito ímpar repetido várias vezes
    r = unique_digits([5, 5, 5])
    assert type(r).__name__ == 'list'
    assert r == [5, 5, 5]
