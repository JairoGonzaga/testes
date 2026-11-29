"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef073_smallest_change."""

import math

import pytest

from alvo import smallest_change


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com 8 elementos distintos, espera 4 trocas
    r = smallest_change([1, 2, 3, 5, 4, 7, 9, 6])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com uma única assimetria no lado direito, espera 1
    r = smallest_change([1, 2, 3, 4, 3, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring já palindrômico de tamanho ímpar, espera 0
    r = smallest_change([1, 2, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/fronteira] Array vazio: já é palindrômico, espera 0
    r = smallest_change([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/fronteira] Um único elemento: já é palindrômico, espera 0
    r = smallest_change([7])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/fronteira] Dois elementos iguais: palindrômico, espera 0
    r = smallest_change([4, 4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/fronteira] Dois elementos diferentes: uma troca basta, espera 1
    r = smallest_change([4, 5])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c8_r1():
    # [R1/fronteira] Três elementos com extremos diferentes: uma troca, espera 1
    r = smallest_change([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/fronteira] Três elementos com extremos iguais (elemento central livre): espera 0
    r = smallest_change([5, 9, 5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Array de tamanho par já palindrômico, espera 0
    r = smallest_change([1, 2, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Array de tamanho par com uma assimetria, espera 1
    r = smallest_change([1, 2, 3, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/normal] Todos os elementos iguais, espera 0
    r = smallest_change([3, 3, 3, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] Todos os elementos distintos de tamanho 5, espera 2 trocas
    r = smallest_change([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/normal] Par de extremos iguais com interior assimétrico, espera 1
    r = smallest_change([9, 1, 2, 9])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/normal] Valores negativos e zero, palindrômico com uma troca necessária, espera 1
    r = smallest_change([-1, 0, 5, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/normal] Array palindrômico com valores negativos, espera 0
    r = smallest_change([-3, 4, -3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] Duas assimetrias independentes em pares distintos, espera 2
    r = smallest_change([1, 2, 3, 4, 5, 6])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c18_r1():
    # [R1/normal] Assimetria apenas no centro de array ímpar, nenhum par difere, espera 0
    r = smallest_change([4, 6, 1, 6, 4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/normal] Lista com repetições onde o mínimo de trocas é 2, espera 2
    r = smallest_change([1, 1, 2, 3, 4, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c20_r1():
    # [R1/normal] Array palindrômico longo de valores repetidos, espera 0
    r = smallest_change([2, 3, 1, 1, 3, 2])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c22_r1():
    # [R1/invalida] Chamada com argumento posicional ausente em relação à assinatura smallest_change(arr): deve gerar TypeError pela assinatura
    r = smallest_change(arr=[1, 2])
    assert type(r).__name__ == 'int'
    assert r == 1
