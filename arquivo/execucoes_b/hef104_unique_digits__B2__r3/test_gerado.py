"""Testes gerados pela condição B2 (agente v2) para hef104_unique_digits."""

import math

import pytest

from alvo import unique_digits


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove elementos com algum dígito par e ordena crescente
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos possuem dígito par, retorno vazio
    assert unique_digits([152, 323, 1422, 10]) == []


def test_c3_r1():
    # [R1/normal] Lista vazia de entrada devolve lista vazia
    assert unique_digits([]) == []


def test_c4_r1():
    # [R1/normal] Um único elemento sem dígito par é devolvido
    assert unique_digits([7]) == [7]


def test_c5_r1():
    # [R1/normal] Um único elemento com dígito par é removido
    assert unique_digits([2]) == []


def test_c6_r1():
    # [R1/normal] Ordenação crescente de elementos válidos fora de ordem na entrada
    assert unique_digits([99, 1, 35, 17]) == [1, 17, 35, 99]


def test_c7_r1():
    # [R1/normal] Todos os elementos válidos (apenas dígitos ímpares) são mantidos e ordenados
    assert unique_digits([913, 571, 3, 53]) == [3, 53, 571, 913]


def test_c8_r1():
    # [R1/normal] Números com dígito par em qualquer posição (início, meio ou fim) são removidos
    assert unique_digits([1, 21, 13, 31, 5]) == [1, 5, 13, 31]


def test_c9_r1():
    # [R1/normal] Duplicatas de elementos válidos são preservadas e ordenadas
    assert unique_digits([11, 3, 11, 3]) == [3, 3, 11, 11]


def test_c10_r1():
    # [R1/normal] Duplicatas de elementos com dígito par são todas removidas
    assert unique_digits([2, 2, 13, 2]) == [13]


def test_c11_r1():
    # [R1/normal] Mistura de válidos e inválidos: apenas os válidos permanecem, ordenados
    assert unique_digits([246, 9, 135, 8, 77, 40]) == [9, 77, 135]


def test_c12_r1():
    # [R1/normal] Dígito zero é par: número contendo 0 é removido
    assert unique_digits([101, 111]) == [111]


def test_c13_r1():
    # [R1/normal] Dígito 1 (ímpar) não causa remoção: 1 é mantido
    assert unique_digits([1, 11, 111]) == [1, 11, 111]


def test_c14_r1():
    # [R1/fronteira] Dígito 9 é o maior ímpar: número com 9 é mantido
    assert unique_digits([9, 99, 999]) == [9, 99, 999]


def test_c15_r1():
    # [R1/fronteira] Limite inferior do dígito par 0 versus ímpar 1 na mesma lista
    assert unique_digits([10, 1]) == [1]


def test_c16_r1():
    # [R1/fronteira] Limite 8 (par) é removido, enquanto 7 (ímpar) é mantido
    assert unique_digits([8, 7, 18, 17]) == [7, 17]


def test_c17_r1():
    # [R1/fronteira] Valor 1 (menor inteiro positivo, apenas dígito ímpar) é mantido
    assert unique_digits([1]) == [1]


def test_c18_r1():
    # [R1/fronteira] Valor 2 (menor inteiro positivo com dígito par) é removido
    assert unique_digits([2, 3]) == [3]


def test_c19_r1():
    # [R1/normal] Números grandes: apenas os que têm somente dígitos ímpares permanecem
    assert unique_digits([13579, 135792, 1000000001, 99999999999]) == [13579, 1000000001, 99999999999]


def test_c20_r1():
    # [R1/normal] Ordenação é numérica crescente, não lexicográfica (10 antes de 100 não se aplica: validar 3 antes de 11 e 111)
    assert unique_digits([111, 3, 11, 31]) == [3, 11, 31, 111]


def test_c21_r1():
    # [R1/normal] Nenhum elemento válido resulta em lista vazia
    assert unique_digits([20, 40, 60, 80]) == []


def test_c22_r1():
    # [R1/normal] Todos os elementos válidos: retorno é a mesma sequência ordenada
    assert unique_digits([5, 3, 1, 7, 9]) == [1, 3, 5, 7, 9]
