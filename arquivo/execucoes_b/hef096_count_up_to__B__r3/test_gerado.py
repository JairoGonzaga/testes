"""Testes gerados pela condição B (agente) para hef096_count_up_to."""

import math

import pytest

from alvo import count_up_to


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: primos menores que 5 são [2,3]
    assert count_up_to(5) == [2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: primos menores que 11 são [2,3,5,7]
    assert count_up_to(11) == [2, 3, 5, 7]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: primos menores que 20
    assert count_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: primos menores que 18
    assert count_up_to(18) == [2, 3, 5, 7, 11, 13, 17]


def test_c5_r1():
    # [R1/fronteira] n=0 retorna lista vazia
    assert count_up_to(0) == []


def test_c6_r1():
    # [R1/fronteira] n=1 retorna lista vazia (1 não é primo e não é menor que 1)
    assert count_up_to(1) == []


def test_c7_r1():
    # [R1/fronteira] n=2 retorna lista vazia, pois apenas inteiros menores que 2 são considerados
    assert count_up_to(2) == []


def test_c8_r1():
    # [R1/fronteira] n=3 retorna apenas [2], o primo estritamente menor que 3
    assert count_up_to(3) == [2]


def test_c9_r1():
    # [R1/fronteira] n igual a um primo (5) não deve incluir o próprio 5 no resultado
    assert count_up_to(5) == [2, 3]


def test_c10_r1():
    # [R1/fronteira] n=6, logo após um primo, inclui o 5 por ser menor que n
    assert count_up_to(6) == [2, 3, 5]


def test_c11_r1():
    # [R1/normal] Números compostos e 1 não são incluídos; apenas primos menores que n
    assert count_up_to(10) == [2, 3, 5, 7]


def test_c12_r1():
    # [R1/normal] Para n=100 os primos menores que 100 são os 25 primos conhecidos, terminando em 97
    assert count_up_to(100) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
