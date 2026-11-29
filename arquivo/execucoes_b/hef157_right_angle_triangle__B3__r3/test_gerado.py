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
    # [R1/normal] Triângulo não retângulo 1-2-3 (exemplo da docstring, deve ser False)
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
    # [R1/normal] Triângulo equilátero 2-2-2 (não é retângulo)
    r = right_angle_triangle(2, 2, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Triângulo isósceles 2-2-3 (não é retângulo)
    r = right_angle_triangle(2, 2, 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Triângulo retângulo com lados na ordem não crescente 5-3-4 (ordem dos argumentos não importa)
    r = right_angle_triangle(5, 3, 4)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Triângulo retângulo com hipotenusa no primeiro argumento 5-4-3
    r = right_angle_triangle(5, 4, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] Triângulo retângulo com hipotenusa no meio 4-5-3
    r = right_angle_triangle(4, 5, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Triângulo retângulo com lados em ponto flutuante 0.6-0.8-1.0
    r = right_angle_triangle(0.6, 0.8, 1.0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Triângulo com lados muito diferentes 1-1-10 (desigualdade triangular violada, não retângulo)
    r = right_angle_triangle(1, 1, 10)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Lados iguais 1-1-1 (equilátero, não retângulo)
    r = right_angle_triangle(1, 1, 1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] Quase retângulo: 3-4-5.0001 deve ser False por pouco (limite da igualdade de Pitágoras)
    r = right_angle_triangle(3, 4, 5.0001)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Quase retângulo: 3-4-4.9999 deve ser False por pouco
    r = right_angle_triangle(3, 4, 4.9999)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] Lado zero 0-3-4: sem triângulo válido, não pode ser retângulo
    r = right_angle_triangle(0, 3, 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Lados nulos 0-0-0
    r = right_angle_triangle(0, 0, 0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/invalida] Lado negativo -3-4-5 (comprimento inválido para triângulo)
    r = right_angle_triangle(-3, 4, 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/invalida] Todos os lados negativos -3-4-5
    r = right_angle_triangle(-3, -4, -5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/invalida] Lado infinito inf-4-5 (comprimento não finito)
    r = right_angle_triangle(float('inf'), 4, 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/invalida] Lado NaN 3-nan-5 (comprimento não numérico válido)
    r = right_angle_triangle(3, float('nan'), 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c24_r1():
    # [R1/normal] Triângulo retângulo com escala não inteira 1.5-2-2.5 (3-4-5 escalado)
    r = right_angle_triangle(1.5, 2, 2.5)
    assert type(r).__name__ == 'bool'
    assert r == True
