"""Testes gerados pela condição B2 (agente v2) para hef104_unique_digits."""

import math

import pytest

from alvo import unique_digits


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove elementos com algum dígito par e ordena crescentemente
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos possuem dígito par, resultado vazio
    assert unique_digits([152, 323, 1422, 10]) == []


def test_c3_r1():
    # [R1/normal] Lista vazia de entrada devolve lista vazia
    assert unique_digits([]) == []


def test_c4_r1():
    # [R1/normal] Lista com um único inteiro sem dígito par é devolvida
    assert unique_digits([7]) == [7]


def test_c5_r1():
    # [R1/normal] Lista com um único inteiro com dígito par é descartada
    assert unique_digits([8]) == []


def test_c6_r1():
    # [R1/normal] Todos os elementos sem dígitos pares: devolve todos ordenados
    assert unique_digits([9, 1, 3, 11, 555]) == [1, 3, 9, 11, 555]


def test_c7_r1():
    # [R1/normal] Ordenação crescente numérica (não lexicográfica): 10 não tem dígito par? 10 tem 0, logo descartado; verifica ordem com 111, 13, 35
    assert unique_digits([111, 13, 35, 3]) == [3, 13, 35, 111]


def test_c8_r1():
    # [R1/normal] Elementos repetidos sem dígito par são mantidos na saída ordenada
    assert unique_digits([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_c9_r1():
    # [R1/normal] Elementos repetidos com dígito par são todos descartados
    assert unique_digits([2, 2, 5, 5]) == [5, 5]


def test_c10_r1():
    # [R1/normal] Lista desordenada com mistura de elementos válidos e inválidos
    assert unique_digits([99, 20, 7, 40, 5]) == [5, 7, 99]


def test_c11_r1():
    # [R1/normal] Número com dígito par apenas no meio é descartado
    assert unique_digits([1218]) == []


def test_c12_r1():
    # [R1/normal] Número com dígito par apenas no final é descartado
    assert unique_digits([135, 137, 1351, 1350]) == [135, 137, 1351]


def test_c13_r1():
    # [R1/normal] Zero como dígito par faz o número ser descartado
    assert unique_digits([101, 303, 505]) == [303, 505]


def test_c14_r1():
    # [R1/fronteira] Número 1 (menor inteiro positivo, sem dígito par) é mantido
    assert unique_digits([1]) == [1]


def test_c15_r1():
    # [R1/fronteira] Dígito 2 é o menor dígito par positivo: 2 é descartado enquanto 3 é mantido
    assert unique_digits([2, 3]) == [3]


def test_c16_r1():
    # [R1/fronteira] Dígito 9 (maior dígito ímpar) é mantido, 8 é descartado
    assert unique_digits([9, 8]) == [9]


def test_c17_r1():
    # [R1/fronteira] Número muito grande só com dígitos ímpares é mantido
    assert unique_digits([int('1' * 40), int('9' * 40)]) == [int('1' * 40), int('9' * 40)]


def test_c18_r1():
    # [R1/fronteira] Número muito grande com um dígito par no final é descartado
    assert unique_digits([int('1' * 40 + '2'), 5]) == [5]


def test_c19_r1():
    # [R1/normal] Lista com apenas elementos de um dígito ímpar é ordenada
    assert unique_digits([9, 1, 7, 3, 5]) == [1, 3, 5, 7, 9]


def test_c20_r1():
    # [R1/normal] Lista de tamanho maior com mistura, verifica remoção e ordenação completa
    assert unique_digits([246, 135, 7, 80, 91, 13, 4, 333, 1]) == [1, 7, 13, 91, 135, 333]


def test_c21_r1():
    # [R1/invalida] Entrada que não é lista (inteiro) deve levantar exceção
    with pytest.raises(TypeError):
        unique_digits(15)


def test_c22_r1():
    # [R1/invalida] Entrada None deve levantar exceção
    with pytest.raises(TypeError):
        unique_digits(None)
