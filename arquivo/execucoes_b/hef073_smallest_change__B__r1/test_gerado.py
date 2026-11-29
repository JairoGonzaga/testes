"""Testes gerados pela condição B (agente) para hef073_smallest_change."""

import math

import pytest

from alvo import smallest_change


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: array com 4 pares divergentes precisa de 4 alterações
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: uma única divergência entre pares espelhados exige 1 alteração
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: array já palindrômico retorna 0
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_c4_r1():
    # [R1/fronteira] Array vazio já é palindrômico, nenhuma alteração necessária
    assert smallest_change([]) == 0


def test_c5_r1():
    # [R1/fronteira] Array com um único elemento é palindrômico, retorna 0
    assert smallest_change([7]) == 0


def test_c6_r1():
    # [R1/fronteira] Array com dois elementos distintos: uma alteração torna-o palindrômico
    assert smallest_change([1, 2]) == 1


def test_c7_r1():
    # [R1/fronteira] Array com dois elementos iguais já é palindrômico
    assert smallest_change([5, 5]) == 0


def test_c8_r1():
    # [R1/normal] Todos os pares espelhados divergentes: 3 pares, 3 alterações
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3


def test_c9_r1():
    # [R1/normal] Array de tamanho ímpar com elemento central livre: alterar apenas o par divergente
    assert smallest_change([1, 9, 2]) == 1


def test_c10_r1():
    # [R1/normal] Valores repetidos iguais em todas as posições: palindrômico, retorna 0
    assert smallest_change([4, 4, 4, 4]) == 0


def test_c11_r1():
    # [R1/normal] Valores negativos são tratados como inteiros comuns na comparação espelhada
    assert smallest_change([-1, 3, -2]) == 1


def test_c12_r1():
    # [R1/normal] Par espelhado com valores grandes divergentes exige uma alteração
    assert smallest_change([1000000, 0, 2000000]) == 1
