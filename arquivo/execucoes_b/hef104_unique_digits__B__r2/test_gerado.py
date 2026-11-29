"""Testes gerados pela condição B (agente) para hef104_unique_digits."""

import math

import pytest

from alvo import unique_digits


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove elementos com algum dígito par e ordena o resultado em ordem crescente
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos possuem algum dígito par, resultado deve ser lista vazia
    assert unique_digits([152, 323, 1422, 10]) == []


def test_c3_r1():
    # [R1/normal] Lista com todos os elementos sem dígitos pares: todos devem ser retornados ordenados
    assert unique_digits([311, 1, 37, 9]) == [1, 9, 37, 311]


def test_c4_r1():
    # [R1/normal] A ordenação deve ser crescente mesmo quando a entrada está em ordem decrescente
    assert unique_digits([99, 75, 13]) == [13, 75, 99]


def test_c5_r1():
    # [R1/normal] Um único dígito par (2) em um número exclui esse número do resultado, mesmo que os demais dígitos sejam ímpares
    assert unique_digits([135, 137, 521]) == [135, 137]


def test_c6_r1():
    # [R1/fronteira] Lista vazia: nenhum elemento a filtrar, resultado vazio
    assert unique_digits([]) == []


def test_c7_r1():
    # [R1/fronteira] Lista com um único elemento sem dígito par é retornada
    assert unique_digits([7]) == [7]


def test_c8_r1():
    # [R1/fronteira] Lista com um único elemento com dígito par resulta em lista vazia
    assert unique_digits([8]) == []


def test_c9_r1():
    # [R1/fronteira] O número 1 (menor inteiro positivo, apenas dígito ímpar) é mantido
    assert unique_digits([1]) == [1]


def test_c10_r1():
    # [R1/fronteira] O dígito 0 é par: o número 10 deve ser excluído
    assert unique_digits([10, 11]) == [11]


def test_c11_r1():
    # [R1/fronteira] Elementos repetidos sem dígito par devem aparecer repetidos no resultado ordenado
    assert unique_digits([11, 11, 3, 3]) == [3, 3, 11, 11]


def test_c12_r1():
    # [R1/fronteira] Número grande composto apenas de dígitos ímpares é mantido
    assert unique_digits([9999999999999999999999]) == [9999999999999999999999]
