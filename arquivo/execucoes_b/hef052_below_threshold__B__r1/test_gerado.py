"""Testes gerados pela condição B (agente) para hef052_below_threshold."""

import math

import pytest

from alvo import below_threshold


def test_c1_r1():
    # [R1/normal] Todos os números da lista estão abaixo do limite (exemplo da docstring), deve retornar True
    assert below_threshold([1, 2, 4, 10], 100) == True


def test_c2_r1():
    # [R1/normal] Um dos números (20) é maior ou igual ao limite (5), deve retornar False (exemplo da docstring)
    assert below_threshold([1, 20, 4, 10], 5) == False


def test_c3_r1():
    # [R1/fronteira] Elemento exatamente igual ao limite não está abaixo dele, deve retornar False
    assert below_threshold([1, 5, 3], 5) == False


def test_c4_r1():
    # [R1/fronteira] Elemento imediatamente abaixo do limite (4 < 5) com todos os demais abaixo, deve retornar True
    assert below_threshold([4, 3, 2], 5) == True


def test_c5_r1():
    # [R1/fronteira] Lista vazia: não há elementos que violem a condição, deve retornar True (quantificador universal sobre conjunto vazio)
    assert below_threshold([], 5) == True


def test_c6_r1():
    # [R1/fronteira] Lista com um único elemento igual ao limite, deve retornar False
    assert below_threshold([10], 10) == False


def test_c7_r1():
    # [R1/normal] Números negativos abaixo do limite positivo, deve retornar True
    assert below_threshold([-5, -10, -1], 0) == True


def test_c8_r1():
    # [R1/normal] Limite negativo com elemento acima dele, deve retornar False
    assert below_threshold([-5, -3], -4) == False


def test_c9_r1():
    # [R1/normal] Elemento muito acima do limite em lista de um único item, deve retornar False
    assert below_threshold([100], 1) == False


def test_c10_r1():
    # [R1/fronteira] Números grandes (acima de 10**18) com limite também grande, todos abaixo, deve retornar True
    assert below_threshold([10**18, 10**18 - 1], 10**19) == True
