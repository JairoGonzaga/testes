"""Testes gerados pela condição B2 (agente v2) para hef072_will_it_fly."""

import math

import pytest

from alvo import will_it_fly


def test_c1_r1():
    # [R1/normal] Lista não palindrômica com soma abaixo do limite deve retornar False (desbalanceada)
    assert will_it_fly([1, 2], 5) == False


def test_c2_r1():
    # [R1/normal] Palindromo com soma acima do limite deve retornar False
    assert will_it_fly([3, 2, 3], 1) == False


def test_c3_r1():
    # [R1/normal] Palindromo com soma abaixo do limite deve retornar True
    assert will_it_fly([3, 2, 3], 9) == True


def test_c4_r1():
    # [R1/normal] Lista de um único elemento palindrômica com soma abaixo do limite deve retornar True
    assert will_it_fly([3], 5) == True


def test_c5_r1():
    # [R1/fronteira] Palindromo com soma exatamente igual ao limite deve retornar True (limite inclusivo)
    assert will_it_fly([3, 2, 3], 8) == True


def test_c6_r1():
    # [R1/fronteira] Palindromo com soma uma unidade acima do limite deve retornar False
    assert will_it_fly([3, 2, 3], 7) == False


def test_c7_r1():
    # [R1/fronteira] Lista de um elemento com soma exatamente igual ao limite deve retornar True
    assert will_it_fly([5], 5) == True


def test_c8_r1():
    # [R1/fronteira] Lista de um elemento com soma uma unidade acima do limite deve retornar False
    assert will_it_fly([5], 4) == False


def test_c9_r1():
    # [R1/normal] Lista vazia é palindrômica e tem soma 0, abaixo de qualquer limite positivo, deve retornar True
    assert will_it_fly([], 1) == True


def test_c10_r1():
    # [R1/fronteira] Lista vazia com limite 0: soma 0 é igual ao limite, deve retornar True
    assert will_it_fly([], 0) == True


def test_c11_r1():
    # [R1/normal] Palindromo de tamanho par com soma abaixo do limite deve retornar True
    assert will_it_fly([1, 2, 2, 1], 10) == True


def test_c12_r1():
    # [R1/normal] Palindromo de tamanho par com soma acima do limite deve retornar False
    assert will_it_fly([1, 2, 2, 1], 5) == False


def test_c13_r1():
    # [R1/normal] Lista com dois elementos iguais (palindromo) com soma abaixo do limite deve retornar True
    assert will_it_fly([4, 4], 10) == True


def test_c14_r1():
    # [R1/normal] Lista com dois elementos diferentes (não palindromo) com soma abaixo do limite deve retornar False
    assert will_it_fly([4, 5], 10) == False


def test_c15_r1():
    # [R1/normal] Lista não palindrômica cuja soma também excede o limite deve retornar False
    assert will_it_fly([1, 2, 3], 3) == False


def test_c16_r1():
    # [R1/normal] Palindromo com elementos de tamanho 5 e soma abaixo do limite deve retornar True
    assert will_it_fly([1, 2, 9, 2, 1], 20) == True


def test_c17_r1():
    # [R1/normal] Palindromo com elemento assimétrico no meio, soma dentro do limite, deve retornar True
    assert will_it_fly([7, 0, 7], 14) == True


def test_c18_r1():
    # [R1/normal] Lista quase palindrômica (apenas último elemento difere) com soma abaixo do limite deve retornar False
    assert will_it_fly([1, 2, 1, 3], 100) == False


def test_c19_r1():
    # [R1/normal] Palindromo com elementos zero e limite zero, soma zero, deve retornar True
    assert will_it_fly([0, 0, 0], 0) == True


def test_c20_r1():
    # [R1/normal] Palindromo com soma negativa de elementos e limite maior, deve retornar True
    assert will_it_fly([-2, 5, -2], 10) == True
