"""Testes gerados pela condição B (agente) para hef072_will_it_fly."""

import math

import pytest

from alvo import will_it_fly


def test_c1_r1():
    # [R1/normal] Lista desbalanceada com soma abaixo do limite deve retornar False (exemplo da docstring)
    assert will_it_fly([1, 2], 5) == False


def test_c2_r1():
    # [R1/normal] Lista palindrômica cuja soma excede o peso máximo deve retornar False (exemplo da docstring)
    assert will_it_fly([3, 2, 3], 1) == False


def test_c3_r1():
    # [R1/normal] Lista palindrômica com soma abaixo do peso máximo deve retornar True (exemplo da docstring)
    assert will_it_fly([3, 2, 3], 9) == True


def test_c4_r1():
    # [R1/normal] Lista de um único elemento (palindrômica) com soma abaixo do peso máximo deve retornar True (exemplo da docstring)
    assert will_it_fly([3], 5) == True


def test_c5_r1():
    # [R1/fronteira] Soma igual ao peso máximo em lista palindrômica deve retornar True (limite inclusivo: soma <= w)
    assert will_it_fly([3, 2, 3], 8) == True


def test_c6_r1():
    # [R1/fronteira] Soma uma unidade acima do peso máximo em lista palindrômica deve retornar False
    assert will_it_fly([3, 2, 3], 7) == False


def test_c7_r1():
    # [R1/fronteira] Lista vazia é palindrômica e tem soma 0; com peso máximo 0 a soma é igual ao limite e deve retornar True
    assert will_it_fly([], 0) == True


def test_c8_r1():
    # [R1/normal] Lista palindrômica de elementos pares (lista de dois iguais) com soma abaixo do limite deve retornar True
    assert will_it_fly([5, 5], 10) == True


def test_c9_r1():
    # [R1/normal] Lista de dois elementos diferentes com soma dentro do limite continua desbalanceada e deve retornar False, mesmo com soma pequena
    assert will_it_fly([5, 4], 100) == False


def test_c10_r1():
    # [R1/normal] Lista palindrômica de elementos negativos ou zero com soma abaixo do limite deve retornar True
    assert will_it_fly([-1, 0, -1], 0) == True
