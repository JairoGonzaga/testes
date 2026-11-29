"""Testes gerados pela condição B2 (agente v2) para hef072_will_it_fly."""

import math

import pytest

from alvo import will_it_fly


def test_c1_r1():
    # [R1/normal] Lista não palindrômica com soma abaixo do peso máximo deve retornar False (desbalanceada)
    assert will_it_fly([1, 2], 5) == False


def test_c2_r1():
    # [R1/normal] Lista palindrômica com soma acima do peso máximo deve retornar False
    assert will_it_fly([3, 2, 3], 1) == False


def test_c3_r1():
    # [R1/normal] Lista palindrômica com soma abaixo do peso máximo deve retornar True
    assert will_it_fly([3, 2, 3], 9) == True


def test_c4_r1():
    # [R1/normal] Lista de um único elemento palindrômica com soma abaixo do peso máximo deve retornar True
    assert will_it_fly([3], 5) == True


def test_c5_r1():
    # [R1/fronteira] Soma igual ao peso máximo (lado de igualdade, palindrômica) deve retornar True
    assert will_it_fly([3, 2, 3], 8) == True


def test_c6_r1():
    # [R1/fronteira] Soma uma unidade acima do peso máximo (palindrômica) deve retornar False
    assert will_it_fly([3, 2, 3], 7) == False


def test_c7_r1():
    # [R1/fronteira] Lista de um elemento com valor igual ao peso máximo deve retornar True
    assert will_it_fly([5], 5) == True


def test_c8_r1():
    # [R1/fronteira] Lista de um elemento com valor uma unidade acima do peso máximo deve retornar False
    assert will_it_fly([6], 5) == False


def test_c9_r1():
    # [R1/normal] Lista vazia é palindrômica e soma 0 não excede o peso máximo positivo, deve retornar True
    assert will_it_fly([], 5) == True


def test_c10_r1():
    # [R1/fronteira] Lista vazia com peso máximo zero (soma 0 igual ao peso) deve retornar True
    assert will_it_fly([], 0) == True


def test_c11_r1():
    # [R1/normal] Lista de dois elementos iguais (palindrômica) com soma abaixo do peso deve retornar True
    assert will_it_fly([4, 4], 10) == True


def test_c12_r1():
    # [R1/normal] Lista de dois elementos iguais com soma acima do peso deve retornar False
    assert will_it_fly([4, 4], 7) == False


def test_c13_r1():
    # [R1/normal] Lista de quatro elementos não palindrômica com soma abaixo do peso deve retornar False
    assert will_it_fly([1, 2, 3, 4], 100) == False


def test_c14_r1():
    # [R1/normal] Lista de quatro elementos palindrômica com soma igual ao peso deve retornar True
    assert will_it_fly([1, 2, 2, 1], 6) == True


def test_c15_r1():
    # [R1/normal] Lista de cinco elementos palindrômica com soma acima do peso deve retornar False
    assert will_it_fly([1, 5, 9, 5, 1], 20) == False


def test_c16_r1():
    # [R1/normal] Lista palindrômica com elementos zero e soma zero abaixo de peso positivo deve retornar True
    assert will_it_fly([0, 0, 0], 1) == True


def test_c17_r1():
    # [R1/normal] Lista quase palindrômica (último elemento diferente) com soma baixa deve retornar False
    assert will_it_fly([1, 2, 3, 2, 2], 100) == False


def test_c18_r1():
    # [R1/normal] Lista com elementos negativos palindrômica e soma abaixo do peso deve retornar True
    assert will_it_fly([-1, 2, -1], 5) == True


def test_c19_r1():
    # [R1/normal] Lista palindrômica longa com soma dentro do limite deve retornar True
    assert will_it_fly([1, 2, 3, 4, 5, 4, 3, 2, 1], 100) == True


def test_c20_r1():
    # [R1/normal] Lista palindrômica com soma acima do peso máximo (peso zero) deve retornar False
    assert will_it_fly([1, 2, 1], 0) == False


def test_c21_r1():
    # [R1/normal] Lista não palindrômica com soma igual ao peso deve retornar False (balanceamento prevalece)
    assert will_it_fly([1, 2], 3) == False


def test_c22_r1():
    # [R1/normal] Lista palindrômica com soma muito acima do peso (valores grandes) deve retornar False
    assert will_it_fly([1000, 2000, 1000], 3000) == False
