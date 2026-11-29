"""Testes gerados pela condição B (agente) para hef052_below_threshold."""

import math

import pytest

from alvo import below_threshold


def test_c1_r1():
    # [R1/normal] Todos os números da lista estão abaixo do limiar (exemplo da docstring)
    assert below_threshold([1, 2, 4, 10], 100) == True


def test_c2_r1():
    # [R1/normal] Há um número acima do limiar, no meio da lista (exemplo da docstring)
    assert below_threshold([1, 20, 4, 10], 5) == False


def test_c3_r1():
    # [R1/fronteira] Um elemento igual ao limiar não está abaixo dele, portanto deve retornar False
    assert below_threshold([1, 5, 3], 5) == False


def test_c4_r1():
    # [R1/fronteira] Todos os elementos estão exatamente um abaixo do limiar, deve retornar True
    assert below_threshold([1, 2, 3, 4], 5) == True


def test_c5_r1():
    # [R1/fronteira] Lista vazia: não há nenhum número que esteja acima ou igual ao limiar, por isso todos (nenhum) estão abaixo
    assert below_threshold([], 10) == True


def test_c6_r1():
    # [R1/fronteira] Lista com um único elemento igual ao limiar, deve retornar False
    assert below_threshold([7], 7) == False


def test_c7_r1():
    # [R1/normal] Lista com um único elemento abaixo do limiar, deve retornar True
    assert below_threshold([3], 7) == True


def test_c8_r1():
    # [R1/normal] Elementos negativos abaixo do limiar, deve retornar True
    assert below_threshold([-5, -10, -1], 0) == True


def test_c9_r1():
    # [R1/normal] Limiar negativo com elemento acima dele, deve retornar False
    assert below_threshold([-3, 2], -1) == False


def test_c10_r1():
    # [R1/fronteira] O último elemento da lista é o único que atinge o limiar, deve retornar False
    assert below_threshold([1, 2, 3, 10], 10) == False


def test_c11_r1():
    # [R1/fronteira] O primeiro elemento da lista é o único que ultrapassa o limiar, deve retornar False
    assert below_threshold([10, 1, 2], 5) == False
