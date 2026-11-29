"""Testes gerados pela condição B (agente) para hef072_will_it_fly."""

import math

import pytest

from alvo import will_it_fly


def test_c1_r1():
    # [R1/normal] Lista desbalanceada (não palindromo) com soma abaixo do peso máximo deve retornar False
    assert will_it_fly([1, 2], 5) == False


def test_c2_r1():
    # [R1/normal] Lista balanceada (palindromo) cuja soma excede o peso máximo deve retornar False
    assert will_it_fly([3, 2, 3], 1) == False


def test_c3_r1():
    # [R1/normal] Lista balanceada (palindromo) com soma abaixo do peso máximo deve retornar True
    assert will_it_fly([3, 2, 3], 9) == True


def test_c4_r1():
    # [R1/normal] Lista com um único elemento (palindromo) com soma abaixo do peso máximo deve retornar True
    assert will_it_fly([3], 5) == True


def test_c5_r1():
    # [R1/fronteira] Soma igual ao peso máximo (palindromo) deve retornar True, pois a regra usa 'menor ou igual'
    assert will_it_fly([3, 2, 3], 8) == True


def test_c6_r1():
    # [R1/fronteira] Soma uma unidade acima do peso máximo (palindromo) deve retornar False
    assert will_it_fly([3, 2, 3], 7) == False


def test_c7_r1():
    # [R1/fronteira] Lista vazia (palindromo trivial) com soma 0 e peso máximo 0 deve retornar True, pois soma é igual ao limite
    assert will_it_fly([], 0) == True


def test_c8_r1():
    # [R1/fronteira] Lista de elemento único com soma igual ao peso máximo deve retornar True
    assert will_it_fly([5], 5) == True


def test_c9_r1():
    # [R1/normal] Lista desbalanceada com soma excedendo o peso máximo deve retornar False
    assert will_it_fly([1, 2, 3], 2) == False


def test_c10_r1():
    # [R1/normal] Palindromo de números pares com soma abaixo do limite deve retornar True
    assert will_it_fly([4, 6, 6, 4], 30) == True
