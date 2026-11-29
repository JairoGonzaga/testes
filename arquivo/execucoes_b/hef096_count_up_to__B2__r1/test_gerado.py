"""Testes gerados pela condição B2 (agente v2) para hef096_count_up_to."""

import math

import pytest

from alvo import count_up_to


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: primos menores que 5 são [2, 3]
    assert count_up_to(5) == [2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: primos menores que 11
    assert count_up_to(11) == [2, 3, 5, 7]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: primos menores que 20
    assert count_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: primos menores que 18
    assert count_up_to(18) == [2, 3, 5, 7, 11, 13, 17]


def test_c5_r1():
    # [R1/fronteira] n = 0 retorna lista vazia
    assert count_up_to(0) == []


def test_c6_r1():
    # [R1/fronteira] n = 1 retorna lista vazia (nenhum primo é menor que 1)
    assert count_up_to(1) == []


def test_c7_r1():
    # [R1/fronteira] n = 2 retorna lista vazia, pois 2 não é menor que 2
    assert count_up_to(2) == []


def test_c8_r1():
    # [R1/fronteira] n = 3 retorna apenas [2], o primo estritamente menor que 3
    assert count_up_to(3) == [2]


def test_c9_r1():
    # [R1/fronteira] n = 4 inclui 3 e exclui 4 (4 não é primo e não é menor que 4)
    assert count_up_to(4) == [2, 3]


def test_c10_r1():
    # [R1/fronteira] n = 6 retorna [2, 3, 5]
    assert count_up_to(6) == [2, 3, 5]


def test_c11_r1():
    # [R1/fronteira] n = 7 exclui o próprio 7 (estritamente menor que n)
    assert count_up_to(7) == [2, 3, 5]


def test_c12_r1():
    # [R1/fronteira] n = 8 inclui 7, último primo menor que 8
    assert count_up_to(8) == [2, 3, 5, 7]


def test_c13_r1():
    # [R1/fronteira] n = 13 exclui 13 e termina em 11
    assert count_up_to(13) == [2, 3, 5, 7, 11]


def test_c14_r1():
    # [R1/fronteira] n = 14 inclui 13
    assert count_up_to(14) == [2, 3, 5, 7, 11, 13]


def test_c15_r1():
    # [R1/normal] n = 10 retorna os primos abaixo de 10
    assert count_up_to(10) == [2, 3, 5, 7]


def test_c16_r1():
    # [R1/normal] n = 30 retorna todos os primos abaixo de 30
    assert count_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def test_c17_r1():
    # [R1/normal] n = 50 retorna os 15 primos abaixo de 50
    assert count_up_to(50) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def test_c18_r1():
    # [R1/normal] n = 100 retorna os 25 primos abaixo de 100 (último é 97)
    assert count_up_to(100) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def test_c19_r1():
    # [R1/normal] n = 9 retorna [2, 3, 5, 7]
    assert count_up_to(9) == [2, 3, 5, 7]


def test_c20_r1():
    # [R1/normal] n = 12 retorna os primos abaixo de 12
    assert count_up_to(12) == [2, 3, 5, 7, 11]


def test_c21_r1():
    # [R1/normal] n = 16 retorna os primos abaixo de 16
    assert count_up_to(16) == [2, 3, 5, 7, 11, 13]


def test_c22_r1():
    # [R1/normal] n = 25 retorna os primos abaixo de 25
    assert count_up_to(25) == [2, 3, 5, 7, 11, 13, 17, 19, 23]


def test_c23_r1():
    # [R1/invalida] n negativo está fora do domínio (entrada não negativa); a regra não define o comportamento, portanto não é testado como exceção específica
    with pytest.raises(ValueError):
        count_up_to(-1)
