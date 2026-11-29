"""Testes gerados pela condição B (agente) para hef073_smallest_change."""

import math

import pytest

from alvo import smallest_change


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: array não palindrômico com 4 mudanças necessárias
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: uma única mudança torna o array palindrômico
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: array já palindrômico não exige mudanças
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_c4_r1():
    # [R1/fronteira] Array vazio é trivialmente palindrômico, sem mudanças necessárias
    assert smallest_change([]) == 0


def test_c5_r1():
    # [R1/fronteira] Array com um único elemento é palindrômico
    assert smallest_change([7]) == 0


def test_c6_r1():
    # [R1/fronteira] Array com dois elementos distintos exige exatamente uma mudança
    assert smallest_change([1, 2]) == 1


def test_c7_r1():
    # [R1/fronteira] Array com dois elementos iguais já é palindrômico
    assert smallest_change([5, 5]) == 0


def test_c8_r1():
    # [R1/normal] Array de tamanho par com pares desbalanceados: cada par divergente conta como uma mudança
    assert smallest_change([1, 2, 3, 4]) == 2


def test_c9_r1():
    # [R1/normal] Todos os elementos iguais resulta em palindromo sem mudanças
    assert smallest_change([4, 4, 4, 4, 4]) == 0


def test_c10_r1():
    # [R1/normal] Números negativos são tratados como inteiros comuns
    assert smallest_change([-1, 2, -1]) == 0


def test_c11_r1():
    # [R1/normal] Array com elementos negativos e positivos que exige uma mudança
    assert smallest_change([-3, 5, 9, 2]) == 2
