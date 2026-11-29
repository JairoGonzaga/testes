"""Testes gerados pela condição B (agente) para hef096_count_up_to."""

import math

import pytest

from alvo import count_up_to


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=5 retorna os primos menores que 5
    assert count_up_to(5) == [2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: n=11 retorna os primos menores que 11
    assert count_up_to(11) == [2, 3, 5, 7]


def test_c3_r1():
    # [R1/fronteira] n=0 não há primos menores que 0, retorna lista vazia
    assert count_up_to(0) == []


def test_c4_r1():
    # [R1/fronteira] n=1 não há primos menores que 1, retorna lista vazia
    assert count_up_to(1) == []


def test_c5_r1():
    # [R1/fronteira] n=2 nenhum primo é estritamente menor que 2, retorna lista vazia
    assert count_up_to(2) == []


def test_c6_r1():
    # [R1/fronteira] n=3 o único primo menor que 3 é 2
    assert count_up_to(3) == [2]


def test_c7_r1():
    # [R1/normal] Exemplo da docstring: n=20 retorna os primos menores que 20
    assert count_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_c8_r1():
    # [R1/normal] Exemplo da docstring: n=18 retorna os primos menores que 18 (19 excluído por ser igual ou maior que n)
    assert count_up_to(18) == [2, 3, 5, 7, 11, 13, 17]


def test_c9_r1():
    # [R1/fronteira] n=5 é primo, mas não deve ser incluído pois a regra exige valores estritamente menores que n
    assert count_up_to(5) == [2, 3]
