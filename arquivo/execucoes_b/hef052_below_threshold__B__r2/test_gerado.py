"""Testes gerados pela condição B (agente) para hef052_below_threshold."""

import math

import pytest

from alvo import below_threshold


def test_c1_r1():
    # [R1/normal] Todos os números da lista estão abaixo do limiar (exemplo da docstring) — deve retornar True
    assert below_threshold([1, 2, 4, 10], 100) == True


def test_c2_r1():
    # [R1/normal] Um dos números (20) está acima do limiar (5) — deve retornar False (exemplo da docstring)
    assert below_threshold([1, 20, 4, 10], 5) == False


def test_c3_r1():
    # [R1/fronteira] Lista vazia: não há número que seja igual ou acima do limiar, logo todos estão abaixo (vacuamente verdadeiro)
    assert below_threshold([], 10) == True


def test_c4_r1():
    # [R1/fronteira] Número igual ao limiar não está abaixo dele — deve retornar False
    assert below_threshold([5], 5) == False


def test_c5_r1():
    # [R1/fronteira] Número imediatamente abaixo do limiar (limiar - 1) — deve retornar True
    assert below_threshold([4], 5) == True


def test_c6_r1():
    # [R1/fronteira] Limiar igual a zero com lista contendo zero — zero não está abaixo de zero, deve retornar False
    assert below_threshold([0], 0) == False


def test_c7_r1():
    # [R1/normal] Números negativos abaixo de um limiar positivo — deve retornar True
    assert below_threshold([-10, -5, -1], 0) == True


def test_c8_r1():
    # [R1/normal] Apenas o último elemento da lista ultrapassa o limiar — deve retornar False, verificando que toda a lista é analisada
    assert below_threshold([1, 2, 3, 100], 50) == False


def test_c9_r1():
    # [R1/normal] Apenas o primeiro elemento ultrapassa o limiar — deve retornar False
    assert below_threshold([100, 1, 2, 3], 50) == False


def test_c10_r1():
    # [R1/normal] Lista com um único elemento abaixo do limiar — deve retornar True
    assert below_threshold([7], 8) == True
