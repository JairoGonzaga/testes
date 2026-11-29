"""Testes gerados pela condição B (agente) para hef104_unique_digits."""

import math

import pytest

from alvo import unique_digits


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove elementos com dígito par e ordena crescentemente
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos possuem dígito par, retorna lista vazia
    assert unique_digits([152, 323, 1422, 10]) == []


def test_c3_r1():
    # [R1/normal] Lista com todos os elementos sem dígito par, deve ser retornada ordenada
    assert unique_digits([111, 3, 555, 1]) == [1, 3, 111, 555]


def test_c4_r1():
    # [R1/normal] Ordenação crescente é aplicada mesmo quando a entrada está em ordem decrescente
    assert unique_digits([59, 35, 13]) == [13, 35, 59]


def test_c5_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia
    assert unique_digits([]) == []


def test_c6_r1():
    # [R1/fronteira] Elemento único sem dígito par é retornado na lista
    assert unique_digits([7]) == [7]


def test_c7_r1():
    # [R1/fronteira] Elemento único com dígito par resulta em lista vazia
    assert unique_digits([2]) == []


def test_c8_r1():
    # [R1/fronteira] Zero contém dígito par (0), portanto é excluído
    assert unique_digits([0, 1]) == [1]


def test_c9_r1():
    # [R1/normal] Um dígito par em qualquer posição do número (dezena) basta para excluí-lo
    assert unique_digits([10, 21, 30, 41]) == [21, 41]


def test_c10_r1():
    # [R1/normal] Números com dígitos ímpares apenas são mantidos, mesmo grandes
    assert unique_digits([99999, 13579]) == [13579, 99999]


def test_c11_r1():
    # [R1/normal] Elementos repetidos sem dígito par são mantidos na saída ordenada
    assert unique_digits([11, 11, 3]) == [3, 11, 11]


def test_c12_r1():
    # [R1/fronteira] Número muito grande com todos os dígitos ímpares é retornado
    assert unique_digits([int('1' * 40)]) == [int('1' * 40)]
