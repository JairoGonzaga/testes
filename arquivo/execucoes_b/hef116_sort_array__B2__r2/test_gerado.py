"""Testes gerados pela condição B2 (agente v2) para hef116_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena pelo número de bits 1 e depois pelo valor decimal
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 3, 4, 5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com zero: 0 (zero bits 1) vem primeiro
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 3, 4]


def test_c3_r1():
    # [R1/normal] Ordena pela quantidade de bits 1 (ex.: 3 tem 2 bits, 4 tem 1 bit), não pelo valor decimal
    assert sort_array([3, 4]) == [4, 3]


def test_c4_r1():
    # [R1/normal] Mesma quantidade de bits 1 (1 bit): desempate pelo valor decimal crescente (1, 2, 4, 8)
    assert sort_array([8, 4, 2, 1]) == [1, 2, 4, 8]


def test_c5_r1():
    # [R1/normal] Mesma quantidade de bits 1 (2 bits): desempate pelo valor decimal (3=0b11, 5=0b101, 6=0b110)
    assert sort_array([6, 5, 3]) == [3, 5, 6]


def test_c6_r1():
    # [R1/normal] Caso misto: critério primário (bits 1) e secundário (decimal) combinados
    assert sort_array([7, 1, 3, 12, 5, 16, 6]) == [1, 16, 3, 5, 6, 12, 7]


def test_c7_r1():
    # [R1/normal] Lista já ordenada permanece igual
    assert sort_array([0, 1, 2, 4, 8]) == [0, 1, 2, 4, 8]


def test_c8_r1():
    # [R1/normal] Lista em ordem decrescente de valor com mesma contagem de bits é reordenada crescentemente
    assert sort_array([15, 14, 13, 11]) == [11, 13, 14, 15]


def test_c9_r1():
    # [R1/normal] Valores repetidos são mantidos e agrupados corretamente
    assert sort_array([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_c10_r1():
    # [R1/normal] Lista com um único elemento retorna o mesmo elemento
    assert sort_array([42]) == [42]


def test_c11_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert sort_array([]) == []


def test_c12_r1():
    # [R1/fronteira] Apenas zero: permanece zero
    assert sort_array([0]) == [0]


def test_c13_r1():
    # [R1/fronteira] Valores 0 e 1 (menor contagem de bits, dois lados do limite)
    assert sort_array([1, 0, 1, 0]) == [0, 0, 1, 1]


def test_c14_r1():
    # [R1/fronteira] Potências de dois têm exatamente 1 bit 1; ordenadas por valor
    assert sort_array([1024, 2, 512, 1]) == [1, 2, 512, 1024]


def test_c15_r1():
    # [R1/fronteira] Número com todos os bits 1 (2^k - 1) tem a maior contagem; ex.: 255 (8 bits) vem depois de 127 (7 bits)
    assert sort_array([255, 127, 1]) == [1, 127, 255]


def test_c16_r1():
    # [R1/fronteira] Grandes inteiros não negativos são tratados corretamente
    assert sort_array([10**18, 2**63 - 1, 1]) == [1, 10**18, 2**63 - 1]


def test_c17_r1():
    # [R1/normal] Vários grupos de contagem de bits, cada um ordenado por valor
    assert sort_array([10, 9, 6, 5, 3, 12]) == [3, 5, 6, 9, 10, 12]


def test_c18_r1():
    # [R1/normal] Ordem independente da entrada: permutação de C1 produz o mesmo resultado
    assert sort_array([4, 3, 2, 5, 1]) == [1, 2, 3, 4, 5]


def test_c19_r1():
    # [R1/invalida] Entrada None não é uma lista de inteiros (comportamento fora das regras; não definido)
    with pytest.raises(TypeError):
        sort_array(None)


def test_c20_r1():
    # [R1/invalida] Número negativo viola a precondição de inteiros não negativos
    with pytest.raises(ValueError):
        sort_array([-1, 2, 3])
