"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef157_right_angle_triangle."""

import math

import pytest

from alvo import right_angle_triangle


def test_c1_r1():
    # [R1/normal] Triângulo retângulo clássico 3-4-5 (hipotenusa por último)
    r = right_angle_triangle(3, 4, 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Triângulo não retângulo 1-2-3 (exemplo da docstring)
    r = right_angle_triangle(1, 2, 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] Triângulo retângulo 5-12-13
    r = right_angle_triangle(5, 12, 13)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Triângulo retângulo 6-8-10
    r = right_angle_triangle(6, 8, 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Triângulo acutângulo 4-4-4 (equilátero, sem ângulo reto)
    r = right_angle_triangle(4, 4, 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Triângulo obtusângulo 2-3-4 (sem ângulo reto)
    r = right_angle_triangle(2, 3, 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Triângulo retângulo com lados em ordem permutada (hipotenusa no início)
    r = right_angle_triangle(5, 3, 4)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Triângulo retângulo com hipotenusa no meio (4-5-3)
    r = right_angle_triangle(4, 5, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] Triângulo retângulo isósceles 1-1-√2 com lados não inteiros
    r = right_angle_triangle(1, 1, 1.4142135623730951)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] Triângulo retângulo com lados de ponto flutuante 0.6-0.8-1.0
    r = right_angle_triangle(0.6, 0.8, 1.0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Triângulo inválido (desigualdade triangular falha) 1-1-5
    r = right_angle_triangle(1, 1, 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Triângulo de lados iguais a 1 (equilátero, sem ângulo reto)
    r = right_angle_triangle(1, 1, 1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] Quase-degenerado: soma de dois lados igual ao terceiro (1-2-3 já coberto); aqui 2-2-4 (degenerado, sem ângulo reto)
    r = right_angle_triangle(2, 2, 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Quase-degenerado logo acima do limite de desigualdade triangular: 2-3-4.9999 (não retângulo)
    r = right_angle_triangle(2, 3, 4.9999)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] Limite de Pitágoras: lados 3-4-4.9999 (hipotenusa ligeiramente menor que 5, não retângulo)
    r = right_angle_triangle(3, 4, 4.9999)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] Limite de Pitágoras: lados 3-4-5.0001 (hipotenusa ligeiramente maior que 5, não retângulo)
    r = right_angle_triangle(3, 4, 5.0001)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Lado zero: 0-3-4 (lado não positivo, entrada de fronteira)
    r = right_angle_triangle(0, 3, 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] Lado negativo: -3-4-5 (entrada fora do domínio de comprimentos)
    r = right_angle_triangle(-3, 4, 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/invalida] Entrada com número infinito como lado
    r = right_angle_triangle(3, 4, float('inf'))
    assert type(r).__name__ == 'bool'
    assert r == False
