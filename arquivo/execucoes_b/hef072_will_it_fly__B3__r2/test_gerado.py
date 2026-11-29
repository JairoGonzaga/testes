"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef072_will_it_fly."""

import math

import pytest

from alvo import will_it_fly


def test_c1_r1():
    # [R1/normal] Lista desbalanceada com soma abaixo do peso máximo deve retornar False
    r = will_it_fly([1, 2], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Lista balanceada com soma acima do peso máximo deve retornar False
    r = will_it_fly([3, 2, 3], 1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] Lista balanceada com soma abaixo do peso máximo deve retornar True
    r = will_it_fly([3, 2, 3], 9)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Lista de um único elemento (palíndromo) dentro do peso deve retornar True
    r = will_it_fly([3], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Lista vazia é palíndromo com soma zero; peso máximo não negativo deve retornar True
    r = will_it_fly([], 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/fronteira] Soma exatamente igual ao peso máximo (lado de igualdade) em lista balanceada deve retornar True
    r = will_it_fly([3, 2, 3], 8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/fronteira] Soma uma unidade acima do peso máximo em lista balanceada deve retornar False
    r = will_it_fly([3, 2, 3], 7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Lista de um elemento com soma igual ao peso máximo deve retornar True
    r = will_it_fly([5], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/fronteira] Lista de um elemento com soma uma unidade acima do peso máximo deve retornar False
    r = will_it_fly([5], 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Palíndromo de par de elementos iguais dentro do peso deve retornar True
    r = will_it_fly([4, 4], 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/normal] Lista com mesmos elementos porém fora de ordem (não palíndromo) deve retornar False mesmo com soma baixa
    r = will_it_fly([1, 2, 3], 100)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] Palíndromo de cinco elementos dentro do peso deve retornar True
    r = will_it_fly([1, 2, 3, 2, 1], 9)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] Palíndromo de cinco elementos com soma acima do peso deve retornar False
    r = will_it_fly([1, 2, 3, 2, 1], 8)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] Lista não palíndroma cuja soma excede o peso deve retornar False
    r = will_it_fly([5, 1], 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Palíndromo com elementos zero e peso zero (soma igual ao limite) deve retornar True
    r = will_it_fly([0, 0, 0], 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] Palíndromo com soma de um elemento maior que o peso deve retornar False
    r = will_it_fly([6, 6], 11)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] Lista de dois elementos diferentes com soma abaixo do peso deve retornar False (desbalanceada)
    r = will_it_fly([2, 3], 10)
    assert type(r).__name__ == 'bool'
    assert r == False
