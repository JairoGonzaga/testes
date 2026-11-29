"""Testes gerados pela condição B (agente) para hef073_smallest_change."""

import math

import pytest

from alvo import smallest_change


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: array não palindrômico de tamanho 8 requer 4 alterações
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: apenas uma alteração necessária para tornar o array palindrômico
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: array já palindrômico requer zero alterações
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_c4_r1():
    # [R1/fronteira] Array vazio é trivialmente palindrômico, logo zero alterações
    assert smallest_change([]) == 0


def test_c5_r1():
    # [R1/fronteira] Array com um único elemento é palindrômico, logo zero alterações
    assert smallest_change([7]) == 0


def test_c6_r1():
    # [R1/fronteira] Array de dois elementos distintos requer exatamente uma alteração
    assert smallest_change([1, 2]) == 1


def test_c7_r1():
    # [R1/fronteira] Array de dois elementos iguais já é palindrômico
    assert smallest_change([5, 5]) == 0


def test_c8_r1():
    # [R1/normal] Todos os elementos iguais já formam um palindromo, zero alterações
    assert smallest_change([4, 4, 4, 4, 4]) == 0


def test_c9_r1():
    # [R1/normal] Array de tamanho ímpar cujo elemento central é diferente dos pares: uma alteração em um dos lados resolve
    assert smallest_change([1, 2, 3, 4, 5]) == 2


def test_c10_r1():
    # [R1/normal] Array palindrômico de tamanho par com pares simétricos iguais, zero alterações
    assert smallest_change([1, 2, 2, 1]) == 0


def test_c11_r1():
    # [R1/normal] Array palindrômico com valores negativos, zero alterações
    assert smallest_change([-3, 0, -3]) == 0


def test_c12_r1():
    # [R1/normal] Array não palindrômico com valores negativos: pares desiguais contam como alterações
    assert smallest_change([-1, 5, -2]) == 1


def test_c13_r1():
    # [R1/normal] Array em que todos os pares simétricos diferem: uma alteração por par
    assert smallest_change([1, 2, 3, 4]) == 2
