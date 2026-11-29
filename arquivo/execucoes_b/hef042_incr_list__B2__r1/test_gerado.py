"""Testes gerados pela condição B2 (agente v2) para hef042_incr_list."""

import math

import pytest

from alvo import incr_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista simples de inteiros positivos
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lista com repetições e valor maior
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_c3_r1():
    # [R1/fronteira] Lista vazia devolve lista vazia (nenhum elemento a incrementar)
    assert incr_list([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento
    assert incr_list([7]) == [8]


def test_c5_r1():
    # [R1/fronteira] Zero é incrementado para 1
    assert incr_list([0]) == [1]


def test_c6_r1():
    # [R1/fronteira] Inteiro -1 é incrementado para 0 (limite entre negativo e zero)
    assert incr_list([-1]) == [0]


def test_c7_r1():
    # [R1/normal] Números negativos são incrementados por 1
    assert incr_list([-5, -10, -2]) == [-4, -9, -1]


def test_c8_r1():
    # [R1/normal] Mistura de negativos, zero e positivos
    assert incr_list([-3, 0, 3]) == [-2, 1, 4]


def test_c9_r1():
    # [R1/normal] Todos os elementos iguais são incrementados de forma uniforme
    assert incr_list([4, 4, 4, 4]) == [5, 5, 5, 5]


def test_c10_r1():
    # [R1/normal] Elementos repetidos mantêm a posição e o número de ocorrências
    assert incr_list([1, 1, 2, 2, 1]) == [2, 2, 3, 3, 2]


def test_c11_r1():
    # [R1/normal] Ordem dos elementos é preservada (lista decrescente)
    assert incr_list([9, 7, 5, 3, 1]) == [10, 8, 6, 4, 2]


def test_c12_r1():
    # [R1/normal] Ordem dos elementos é preservada (lista crescente)
    assert incr_list([1, 2, 3, 4, 5]) == [2, 3, 4, 5, 6]


def test_c13_r1():
    # [R1/normal] Valor grande é incrementado corretamente
    assert incr_list([999999]) == [1000000]


def test_c14_r1():
    # [R1/fronteira] Inteiro muito grande (além de 2**63) é incrementado exatamente
    assert incr_list([10**30]) == [10**30 + 1]


def test_c15_r1():
    # [R1/normal] Floats são incrementados por 1
    assert incr_list([1.5, 2.25, 0.0]) == [2.5, 3.25, 1.0]


def test_c16_r1():
    # [R1/fronteira] Float muito pequeno próximo de zero é incrementado por 1
    assert incr_list([1e-10]) == [1 + 1e-10]


def test_c17_r1():
    # [R1/normal] Mistura de inteiros e floats na mesma lista
    assert incr_list([1, 2.5, -0.5]) == [2, 3.5, 0.5]


def test_c18_r1():
    # [R1/normal] Lista original não deve ser alterada: o resultado é uma nova lista com os valores incrementados
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_c19_r1():
    # [R1/normal] Lista de zeros vira lista de uns
    assert incr_list([0, 0, 0]) == [1, 1, 1]


def test_c20_r1():
    # [R1/normal] Lista com valores negativos grandes
    assert incr_list([-1000, -999]) == [-999, -998]


def test_c21_r1():
    # [R1/normal] Lista com muitos elementos mantém tamanho e incrementa cada um
    assert incr_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
