"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef116_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena por quantidade de bits 1 e depois por valor
    r = sort_array([1, 5, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4, 3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com zero incluído (zero tem zero bits 1, vem primeiro)
    r = sort_array([1, 0, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 4, 3]


def test_c3_r1():
    # [R1/normal] Números com mesma quantidade de bits 1 devem ser ordenados pelo valor decimal
    r = sort_array([7, 3, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 6, 7]


def test_c4_r1():
    # [R1/normal] Quantidade de bits 1 diferente tem prioridade sobre o valor decimal (8 tem 1 bit, 3 tem 2 bits)
    r = sort_array([3, 8])
    assert type(r).__name__ == 'list'
    assert r == [8, 3]


def test_c5_r1():
    # [R1/normal] Ordem crescente pela quantidade de bits 1 com valores variados
    r = sort_array([15, 1, 2, 4, 8])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4, 8, 15]


def test_c6_r1():
    # [R1/normal] Lista já ordenada deve permanecer igual
    r = sort_array([0, 1, 2, 3, 4, 5])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 4, 3, 5]


def test_c7_r1():
    # [R1/normal] Lista em ordem inversa deve ser reordenada corretamente
    r = sort_array([5, 4, 3, 2, 1, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 4, 3, 5]


def test_c8_r1():
    # [R1/normal] Valores repetidos devem aparecer juntos e mantidos na saída
    r = sort_array([3, 1, 3, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 3, 3]


def test_c9_r1():
    # [R1/normal] Vários números com a mesma quantidade de bits 1 em ordem decimal
    r = sort_array([12, 10, 9, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [5, 6, 9, 10, 12]


def test_c10_r1():
    # [R1/normal] Potências de dois têm exatamente um bit 1 e devem ser ordenadas pelo valor
    r = sort_array([16, 2, 8, 1, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4, 8, 16]


def test_c11_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia
    r = sort_array([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Lista com um único elemento
    r = sort_array([7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c13_r1():
    # [R1/fronteira] Lista com apenas o zero
    r = sort_array([0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c14_r1():
    # [R1/fronteira] Lista com dois elementos de mesma contagem de bits, fora de ordem
    r = sort_array([2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c15_r1():
    # [R1/fronteira] Dois elementos com quantidades de bits 1 diferentes, na ordem de maior valor primeiro
    r = sort_array([4, 3])
    assert type(r).__name__ == 'list'
    assert r == [4, 3]


def test_c17_r1():
    # [R1/fronteira] Valor 0 versus 1: zero tem zero bits 1 e deve vir antes
    r = sort_array([1, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1]


def test_c18_r1():
    # [R1/fronteira] Todos os elementos com a mesma quantidade de bits 1 (2 bits cada)
    r = sort_array([6, 3, 5, 9])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 6, 9]


def test_c19_r1():
    # [R1/fronteira] Números de 2^k-1 (todos bits 1) misturados com outros valores
    r = sort_array([7, 1, 3, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 3, 7]


def test_c20_r1():
    # [R1/invalida] Entrada com número negativo: fora do domínio (não negativos); regra não define resultado
    r = sort_array([-2, 3, 1])
    assert type(r).__name__ == 'list'
    assert r == [-2, 1, 3]
