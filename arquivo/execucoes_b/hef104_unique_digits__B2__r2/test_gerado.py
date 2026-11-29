"""Testes gerados pela condição B2 (agente v2) para hef104_unique_digits."""

import math

import pytest

from alvo import unique_digits


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove elementos com algum dígito par e ordena crescente
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos têm dígito par, retorna lista vazia
    assert unique_digits([152, 323, 1422, 10]) == []


def test_c3_r1():
    # [R1/normal] Lista vazia de entrada retorna lista vazia
    assert unique_digits([]) == []


def test_c4_r1():
    # [R1/normal] Um único elemento sem dígito par é retornado
    assert unique_digits([7]) == [7]


def test_c5_r1():
    # [R1/normal] Um único elemento com dígito par resulta em lista vazia
    assert unique_digits([8]) == []


def test_c6_r1():
    # [R1/normal] Todos os elementos sem dígito par: retornados em ordem crescente
    assert unique_digits([9, 1, 135, 3]) == [1, 3, 9, 135]


def test_c7_r1():
    # [R1/normal] Entrada desordenada é ordenada na saída
    assert unique_digits([331, 13, 5, 11]) == [5, 11, 13, 331]


def test_c8_r1():
    # [R1/normal] Números com dígito par em qualquer posição são excluídos (dígito par no início)
    assert unique_digits([246, 135]) == [135]


def test_c9_r1():
    # [R1/normal] Dígito par no meio do número exclui o elemento
    assert unique_digits([151, 1341, 555]) == [151, 555]


def test_c10_r1():
    # [R1/normal] Dígito par no final do número exclui o elemento
    assert unique_digits([111, 113, 1112]) == [111, 113]


def test_c11_r1():
    # [R1/normal] Elementos repetidos sem dígito par são mantidos na ordenação
    assert unique_digits([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_c12_r1():
    # [R1/normal] Mistura de elementos válidos e inválidos
    assert unique_digits([2, 4, 17, 39, 80, 1, 357]) == [1, 17, 39, 357]


def test_c13_r1():
    # [R1/normal] Dígito 0 é par e exclui o elemento (ex.: 10, 100)
    assert unique_digits([10, 100, 101, 11]) == [11]


def test_c14_r1():
    # [R1/fronteira] Dígito 1 é ímpar e não exclui (menor dígito ímpar)
    assert unique_digits([1, 11, 111]) == [1, 11, 111]


def test_c15_r1():
    # [R1/fronteira] Dígito 9 é ímpar e não exclui (maior dígito ímpar)
    assert unique_digits([9, 99, 999]) == [9, 99, 999]


def test_c16_r1():
    # [R1/fronteira] Dígito 8 é par (maior dígito par) e exclui o elemento
    assert unique_digits([98, 9, 19]) == [9, 19]


def test_c17_r1():
    # [R1/fronteira] Dígito 2 é par (menor dígito par positivo) e exclui o elemento
    assert unique_digits([12, 21, 13]) == [13]


def test_c18_r1():
    # [R1/fronteira] Inteiro positivo de um único dígito ímpar no limite inferior (1)
    assert unique_digits([1, 2]) == [1]


def test_c19_r1():
    # [R1/normal] Números grandes sem dígito par são retornados e ordenados
    assert unique_digits([999999999999, 13579, 1111111111111]) == [13579, 999999999999, 1111111111111]


def test_c20_r1():
    # [R1/normal] Números grandes com algum dígito par são excluídos
    assert unique_digits([1000000000001, 99999999999999999998]) == []


def test_c21_r1():
    # [R1/normal] Entrada com todos os elementos repetidos sem dígito par
    assert unique_digits([7, 7, 7]) == [7, 7, 7]


def test_c22_r1():
    # [R1/normal] Resultado é ordenado em ordem crescente numérica (não lexicográfica)
    assert unique_digits([11, 3, 19, 5]) == [3, 5, 11, 19]
