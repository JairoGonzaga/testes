"""Testes gerados pela condição B (agente) para hef072_will_it_fly."""

import math

import pytest

from alvo import will_it_fly


def test_c1_r1():
    # [R1/normal] Lista desbalanceada com soma abaixo do limite deve retornar False (exemplo da docstring)
    assert will_it_fly([1, 2], 5) == False


def test_c2_r1():
    # [R1/normal] Lista palindrômica com soma acima do limite deve retornar False (exemplo da docstring)
    assert will_it_fly([3, 2, 3], 1) == False


def test_c3_r1():
    # [R1/normal] Lista palindrômica com soma abaixo do limite deve retornar True (exemplo da docstring)
    assert will_it_fly([3, 2, 3], 9) == True


def test_c4_r1():
    # [R1/normal] Lista de um único elemento (palindrômica) com soma abaixo do limite deve retornar True (exemplo da docstring)
    assert will_it_fly([3], 5) == True


def test_c5_r1():
    # [R1/fronteira] Lista palindrômica com soma exatamente igual ao limite deve retornar True (limite 'menor ou igual')
    assert will_it_fly([3, 2, 3], 8) == True


def test_c6_r1():
    # [R1/fronteira] Lista palindrômica com soma uma unidade acima do limite deve retornar False
    assert will_it_fly([3, 2, 3], 7) == False


def test_c7_r1():
    # [R1/fronteira] Lista vazia é palindrômica e tem soma 0, que não excede nenhum limite não negativo: deve retornar True
    assert will_it_fly([], 0) == True


def test_c8_r1():
    # [R1/fronteira] Lista de um elemento cuja soma iguala exatamente o limite deve retornar True
    assert will_it_fly([5], 5) == True


def test_c9_r1():
    # [R1/normal] Lista de dois elementos iguais (palindrômica) com soma abaixo do limite deve retornar True
    assert will_it_fly([4, 4], 10) == True


def test_c10_r1():
    # [R1/normal] Lista com elementos simétricos porém não iguais na posição espelhada deve retornar False mesmo com soma baixa
    assert will_it_fly([1, 3, 2], 100) == False


def test_c11_r1():
    # [R1/normal] Lista palindrômica com soma acima do limite e com número de elementos ímpar deve retornar False
    assert will_it_fly([5, 1, 5], 10) == False
