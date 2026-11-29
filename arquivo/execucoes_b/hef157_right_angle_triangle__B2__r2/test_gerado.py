"""Testes gerados pela condição B2 (agente v2) para hef157_right_angle_triangle."""

import math

import pytest

from alvo import right_angle_triangle


def test_c1_r1():
    # [R1/normal] Triângulo retângulo clássico 3-4-5 (hipotenusa no último argumento) deve retornar True
    assert right_angle_triangle(3, 4, 5) == True


def test_c2_r1():
    # [R1/normal] Triângulo 1-2-3 não é retângulo (não satisfaz Pitágoras) e deve retornar False
    assert right_angle_triangle(1, 2, 3) == False


def test_c3_r1():
    # [R1/normal] Triângulo retângulo 5-12-13 deve retornar True
    assert right_angle_triangle(5, 12, 13) == True


def test_c4_r1():
    # [R1/normal] Triângulo retângulo 8-15-17 deve retornar True
    assert right_angle_triangle(8, 15, 17) == True


def test_c5_r1():
    # [R1/normal] Triângulo retângulo 7-24-25 deve retornar True
    assert right_angle_triangle(7, 24, 25) == True


def test_c6_r1():
    # [R1/normal] Triângulo equilátero 2-2-2 não é retângulo e deve retornar False
    assert right_angle_triangle(2, 2, 2) == False


def test_c7_r1():
    # [R1/normal] Triângulo isósceles 3-3-4 não é retângulo (3²+3²≠4²) e deve retornar False
    assert right_angle_triangle(3, 3, 4) == False


def test_c9_r1():
    # [R1/normal] Triângulo com lados 6-8-10 (múltiplo de 3-4-5) deve retornar True
    assert right_angle_triangle(6, 8, 10) == True


def test_c10_r1():
    # [R1/normal] Triângulo escaleno 4-5-6 não é retângulo e deve retornar False
    assert right_angle_triangle(4, 5, 6) == False


def test_c11_r1():
    # [R1/normal] Triângulo 2-3-4 não é retângulo e deve retornar False
    assert right_angle_triangle(2, 3, 4) == False


def test_c12_r1():
    # [R1/normal] Triângulo 10-24-26 (múltiplo de 5-12-13) deve retornar True
    assert right_angle_triangle(10, 24, 26) == True


def test_c13_r1():
    # [R1/normal] Triângulo 9-12-15 (múltiplo de 3-4-5) deve retornar True
    assert right_angle_triangle(9, 12, 15) == True


def test_c14_r1():
    # [R1/normal] Triângulo 5-5-7 não é retângulo e deve retornar False
    assert right_angle_triangle(5, 5, 7) == False


def test_c15_r1():
    # [R1/normal] Triângulo com lados reais 1.5-2-2.5 (múltiplo de 3-4-5 por 0.5) deve retornar True
    assert right_angle_triangle(1.5, 2, 2.5) == True


def test_c16_r1():
    # [R1/normal] Triângulo 3-4-6 não é retângulo (3²+4²≠6²) e deve retornar False
    assert right_angle_triangle(3, 4, 6) == False


def test_c17_r1():
    # [R1/normal] Triângulo 4-3-5 com hipotenusa no meio da ordem: a hipótese é a condição de ser retângulo independentemente da ordem dos argumentos, deve retornar True
    assert right_angle_triangle(4, 3, 5) == True


def test_c18_r1():
    # [R1/normal] Triângulo 5-3-4 com a hipotenusa no primeiro argumento deve retornar True
    assert right_angle_triangle(5, 3, 4) == True


def test_c19_r1():
    # [R1/normal] Triângulo 1-1-1 (equilátero unitário) deve retornar False
    assert right_angle_triangle(1, 1, 1) == False


def test_c20_r1():
    # [R1/normal] Triângulo retângulo com lados grandes 300-400-500 deve retornar True
    assert right_angle_triangle(300, 400, 500) == True


def test_c21_r1():
    # [R1/fronteira] Triângulo degenerado 1-1-2 (soma dos menores igual ao maior, não forma triângulo real) — o enunciado não define tratamento específico; mantém-se apenas a verificação de Pitágoras: 1²+1²≠2² → False
    assert right_angle_triangle(1, 1, 2) == False


def test_c22_r1():
    # [R1/fronteira] Lados muito próximos de um retângulo, com diferença de um décimo de unidade, não satisfazem Pitágoras e devem retornar False
    assert right_angle_triangle(3, 4, 5.1) == False
