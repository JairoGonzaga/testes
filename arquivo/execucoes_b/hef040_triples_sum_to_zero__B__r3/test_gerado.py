"""Testes gerados pela condição B (agente) para hef040_triples_sum_to_zero."""

import math

import pytest

from alvo import triples_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista sem nenhum trio distinto somando zero deve retornar False (exemplo da docstring)
    assert triples_sum_to_zero([1, 3, 5, 0]) == False


def test_c2_r1():
    # [R1/normal] Existe trio distinto somando zero (1 + 1 + (-2) não conta por repetição; 1 + 3 + (-2) = 2 não; trio válido com elementos distintos de índice: -2 + 1 + 1 usa índices distintos, mas a docstring retorna
    assert triples_sum_to_zero([1, 3, -2, 1]) == True


def test_c3_r1():
    # [R1/normal] Lista de inteiros positivos sem zero possível como soma de trio deve retornar False
    assert triples_sum_to_zero([1, 2, 3, 7]) == False


def test_c4_r1():
    # [R1/normal] Lista com trio distinto (2, 3, -5) somando zero deve retornar True (exemplo da docstring)
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) == True


def test_c5_r1():
    # [R1/fronteira] Lista com apenas um elemento não possui três elementos distintos e deve retornar False (exemplo da docstring)
    assert triples_sum_to_zero([1]) == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia não possui três elementos distintos e deve retornar False
    assert triples_sum_to_zero([]) == False


def test_c7_r1():
    # [R1/fronteira] Lista com exatamente dois elementos não possui três elementos distintos e deve retornar False
    assert triples_sum_to_zero([0, 0]) == False


def test_c8_r1():
    # [R1/fronteira] Exatamente três elementos distintos somando zero (1, 2, -3) deve retornar True
    assert triples_sum_to_zero([1, 2, -3]) == True


def test_c9_r1():
    # [R1/fronteira] Exatamente três elementos distintos somando diferente de zero (1, 2, 3) deve retornar False
    assert triples_sum_to_zero([1, 2, 3]) == False


def test_c10_r1():
    # [R1/fronteira] Três zeros distintos (posições diferentes) somando zero deve retornar True
    assert triples_sum_to_zero([0, 0, 0]) == True


def test_c11_r1():
    # [R1/normal] Lista contendo apenas números negativos sem trio somando zero deve retornar False
    assert triples_sum_to_zero([-1, -2, -4]) == False


def test_c12_r1():
    # [R1/normal] Trio de elementos distintos somando zero situado no final da lista deve retornar True
    assert triples_sum_to_zero([5, 7, 9, -4, -5, 9]) == True
