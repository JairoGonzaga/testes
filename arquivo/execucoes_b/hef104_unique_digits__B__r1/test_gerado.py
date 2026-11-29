"""Testes gerados pela condição B (agente) para hef104_unique_digits."""

import math

import pytest

from alvo import unique_digits


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: filtra números com dígito par e ordena crescentemente
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os números contêm dígito par, retorno vazio
    assert unique_digits([152, 323, 1422, 10]) == []


def test_c3_r1():
    # [R1/normal] Lista vazia de entrada retorna lista vazia
    assert unique_digits([]) == []


def test_c4_r1():
    # [R1/normal] Números com apenas dígitos ímpares são todos retornados, em ordem crescente
    assert unique_digits([999, 1, 357, 11]) == [1, 11, 357, 999]


def test_c5_r1():
    # [R1/normal] Ordenação crescente numérica (não lexicográfica) é aplicada ao resultado
    assert unique_digits([311, 13, 3, 103]) == [3, 13, 103, 311]


def test_c6_r1():
    # [R1/normal] Elementos repetidos com apenas dígitos ímpares são mantidos na saída
    assert unique_digits([11, 11, 3]) == [3, 11, 11]


def test_c7_r1():
    # [R1/fronteira] Zero contém dígito par (0), portanto deve ser excluído
    assert unique_digits([0, 1, 3]) == [1, 3]


def test_c8_r1():
    # [R1/fronteira] Lista com um único elemento sem dígito par é retornada
    assert unique_digits([7]) == [7]


def test_c9_r1():
    # [R1/fronteira] Lista com um único elemento com dígito par resulta em lista vazia
    assert unique_digits([2]) == []


def test_c10_r1():
    # [R1/fronteira] Número grande composto apenas por dígitos ímpares é mantido
    assert unique_digits([10**30 - 1, 1]) == [1, 10**30 - 1]


def test_c11_r1():
    # [R1/fronteira] Número grande com algum dígito par (10**30 contém zeros) é excluído
    assert unique_digits([10**30, 5]) == [5]
