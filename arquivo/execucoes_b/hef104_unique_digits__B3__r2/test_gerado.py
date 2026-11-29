"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef104_unique_digits."""

import math

import pytest

from alvo import unique_digits


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove números com dígito par e ordena os restantes
    r = unique_digits([15, 33, 1422, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 15, 33]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos têm algum dígito par, resultado vazio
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
    r = unique_digits([2])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/normal] Lista vazia deve resultar em lista vazia
    r = unique_digits([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/normal] Todos os elementos válidos, em ordem já crescente
    r = unique_digits([1, 3, 5, 7, 9])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 5, 7, 9]


def test_c7_r1():
    # [R1/normal] Todos os elementos válidos, em ordem decrescente: a saída deve estar em ordem crescente
    r = unique_digits([9, 7, 5, 3, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 5, 7, 9]


def test_c8_r1():
    # [R1/normal] Elementos repetidos sem dígito par devem ser mantidos e ordenados
    r = unique_digits([11, 3, 11, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 11, 11]


def test_c9_r1():
    # [R1/normal] Mistura de válidos e inválidos onde apenas dígitos ímpares aparecem
    r = unique_digits([135, 246, 357, 468])
    assert type(r).__name__ == 'list'
    assert r == [135, 357]


def test_c10_r1():
    # [R1/normal] Zero contém dígito par, deve ser excluído
    r = unique_digits([0, 1, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 3]


def test_c11_r1():
    # [R1/fronteira] Dígito par 2 no fim de um número ímpar longo: o número é excluído
    r = unique_digits([13, 31, 32])
    assert type(r).__name__ == 'list'
    assert r == [13, 31]


def test_c12_r1():
    # [R1/fronteira] Maior dígito ímpar isolado (9) contra dígito par 8 logo abaixo
    r = unique_digits([9, 8])
    assert type(r).__name__ == 'list'
    assert r == [9]


def test_c13_r1():
    # [R1/fronteira] Número com dígito par apenas na dezena e outro com apenas ímpares
    r = unique_digits([10, 11])
    assert type(r).__name__ == 'list'
    assert r == [11]


def test_c14_r1():
    # [R1/fronteira] Números de um dígito limite: 1 válido, 2 inválido
    r = unique_digits([2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c15_r1():
    # [R1/fronteira] Número com dígitos ímpares e dígito par apenas no meio
    r = unique_digits([131, 141])
    assert type(r).__name__ == 'list'
    assert r == [131]


def test_c16_r1():
    # [R1/fronteira] Valor de dois dígitos todos ímpares no limite inferior da faixa
    r = unique_digits([11, 19])
    assert type(r).__name__ == 'list'
    assert r == [11, 19]


def test_c17_r1():
    # [R1/fronteira] Lista com apenas um elemento inválido
    r = unique_digits([100])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/normal] Ordenação numérica (não lexicográfica): 3 deve vir antes de 11
    r = unique_digits([11, 3, 5])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 11]


def test_c19_r1():
    # [R1/normal] Números grandes apenas com dígitos ímpares são mantidos
    r = unique_digits([111111, 13579])
    assert type(r).__name__ == 'list'
    assert r == [13579, 111111]


def test_c20_r1():
    # [R1/normal] Lista mista de tamanho médio com vários números válidos e inválidos
    r = unique_digits([5, 22, 17, 40, 9, 61])
    assert type(r).__name__ == 'list'
    assert r == [5, 9, 17]
