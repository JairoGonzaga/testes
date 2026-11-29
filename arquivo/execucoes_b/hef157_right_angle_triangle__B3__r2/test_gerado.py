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
    # [R1/normal] Triângulo retângulo 6-8-10 (múltiplo de 3-4-5)
    r = right_angle_triangle(6, 8, 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Triângulo acutângulo equilátero 2-2-2
    r = right_angle_triangle(2, 2, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Triângulo obtusângulo 2-3-4 (quadrado do maior maior que soma dos quadrados)
    r = right_angle_triangle(2, 3, 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Triângulo retângulo 8-15-17
    r = right_angle_triangle(8, 15, 17)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Triângulo retângulo com lados em ordem não crescente 13-12-5 (teste de independência da ordem)
    r = right_angle_triangle(13, 12, 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] Triângulo retângulo com hipotenusa no meio 4-5-3
    r = right_angle_triangle(4, 5, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Triângulo retângulo com lados não inteiros 0.6-0.8-1.0
    r = right_angle_triangle(0.6, 0.8, 1.0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] Quase retângulo: 3-4-5.01 deve ser False (desvio mínimo do ângulo de 90 graus)
    r = right_angle_triangle(3, 4, 5.01)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Quase retângulo: 3-4-4.99 deve ser False (desvio mínimo do ângulo de 90 graus, lado menor que a hipotenusa)
    r = right_angle_triangle(3, 4, 4.99)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] Degenerado: 1-1-2 onde a soma de dois lados é igual ao terceiro (desigualdade triangular no limite)
    r = right_angle_triangle(1, 1, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] Lado zero 0-3-4 (limite inferior de comprimento)
    r = right_angle_triangle(0, 3, 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] Lado de comprimento unitário ínfimo 0.001-0.001-0.001 (valores muito pequenos)
    r = right_angle_triangle(0.001, 0.001, 0.001)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/invalida] Lado negativo -3-4-5 (comprimento inválido)
    r = right_angle_triangle(-3, 4, 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/invalida] Todos os lados negativos -3-(-4)-(-5)
    r = right_angle_triangle(-3, -4, -5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] Triângulo retângulo com lados passados como argumentos nomeados
    r = right_angle_triangle(a=3, b=4, c=5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Triângulo não retângulo com argumentos nomeados 2-3-4
    r = right_angle_triangle(a=2, b=3, c=4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] Triângulo retângulo 9-12-15 (múltiplo de 3-4-5)
    r = right_angle_triangle(9, 12, 15)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] Triângulo retângulo com lados muito grandes 300-400-500
    r = right_angle_triangle(300, 400, 500)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c23_r1():
    # [R1/normal] Triângulo isósceles não retângulo 3-3-4
    r = right_angle_triangle(3, 3, 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c24_r1():
    # [R1/normal] Triângulo isósceles retângulo 1-1-1.4142135623730951 (ângulo de 90 graus com lados iguais)
    r = right_angle_triangle(1, 1, 1.4142135623730951)
    assert type(r).__name__ == 'bool'
    assert r == False
