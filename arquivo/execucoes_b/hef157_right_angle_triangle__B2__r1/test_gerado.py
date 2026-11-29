"""Testes gerados pela condição B2 (agente v2) para hef157_right_angle_triangle."""

import math

import pytest

from alvo import right_angle_triangle


def test_c1_r1():
    # [R1/normal] Triângulo retângulo clássico 3-4-5 na ordem dada retorna True
    assert right_angle_triangle(3, 4, 5) == True


def test_c2_r1():
    # [R1/normal] Triângulo 1-2-3 não é retângulo (não satisfaz Pitágoras), retorna False
    assert right_angle_triangle(1, 2, 3) == False


def test_c3_r1():
    # [R1/normal] Triângulo 5-12-13 retângulo retorna True
    assert right_angle_triangle(5, 12, 13) == True


def test_c4_r1():
    # [R1/normal] Triângulo 8-15-17 retângulo retorna True
    assert right_angle_triangle(8, 15, 17) == True


def test_c5_r1():
    # [R1/normal] Triângulo equilátero 2-2-2 não é retângulo, retorna False
    assert right_angle_triangle(2, 2, 2) == False


def test_c6_r1():
    # [R1/normal] Triângulo isósceles 1-1-1.5 não é retângulo, retorna False
    assert right_angle_triangle(1, 1, 1.5) == False


def test_c8_r1():
    # [R1/normal] Ordem dos lados não importa: hipotenusa no primeiro argumento (5, 3, 4) retorna True
    assert right_angle_triangle(5, 3, 4) == True


def test_c9_r1():
    # [R1/normal] Hipotenusa no meio (4, 5, 3) retorna True
    assert right_angle_triangle(4, 5, 3) == True


def test_c10_r1():
    # [R1/normal] Hipotenusa no último argumento com lados 6-8-10 retorna True
    assert right_angle_triangle(6, 8, 10) == True


def test_c11_r1():
    # [R1/normal] Lados 3-4-6 não formam ângulo reto, retorna False
    assert right_angle_triangle(3, 4, 6) == False


def test_c12_r1():
    # [R1/normal] Lados 2-3-4 (agudo) retorna False
    assert right_angle_triangle(2, 3, 4) == False


def test_c13_r1():
    # [R1/normal] Lados 5-5-7 (obtusângulo) retorna False
    assert right_angle_triangle(5, 5, 7) == False


def test_c14_r1():
    # [R1/normal] Lados não inteiros 0.3-0.4-0.5 retangulares retornam True
    assert right_angle_triangle(0.3, 0.4, 0.5) == True


def test_c15_r1():
    # [R1/normal] Lados 1.5-2-2.5 retangulares retornam True
    assert right_angle_triangle(1.5, 2, 2.5) == True


def test_c16_r1():
    # [R1/fronteira] Quase retângulo logo abaixo da igualdade pitagórica (3, 4, 4.99) retorna False
    assert right_angle_triangle(3, 4, 4.99) == False


def test_c17_r1():
    # [R1/fronteira] Quase retângulo logo acima da igualdade pitagórica (3, 4, 5.01) retorna False
    assert right_angle_triangle(3, 4, 5.01) == False


def test_c18_r1():
    # [R1/fronteira] Desigualdade triangular degenerada (1, 1, 2): soma de dois lados igual ao terceiro, não é triângulo retângulo, retorna False
    assert right_angle_triangle(1, 1, 2) == False


def test_c19_r1():
    # [R1/fronteira] Lados degenerados com zero (0, 3, 4): Pitágoras satisfeito porém não é triângulo; a regra só define o caso de triângulo, espera-se False
    assert right_angle_triangle(0, 3, 4) == False


def test_c20_r1():
    # [R1/invalida] Lado negativo (-3, 4, 5) não forma triângulo, retorna False
    assert right_angle_triangle(-3, 4, 5) == False


def test_c21_r1():
    # [R1/fronteira] Lados grandes 3e8-4e8-5e8 retangulares retornam True
    assert right_angle_triangle(300000000, 400000000, 500000000) == True


def test_c22_r1():
    # [R1/fronteira] Lados muito pequenos 3e-3-4e-3-5e-3 retangulares retornam True
    assert right_angle_triangle(0.003, 0.004, 0.005) == True


def test_c23_r1():
    # [R1/invalida] Lados todos iguais a zero (0, 0, 0) não formam triângulo retângulo, retorna False
    assert right_angle_triangle(0, 0, 0) == False


def test_c24_r1():
    # [R1/normal] Triângulo 9-40-41 retângulo retorna True
    assert right_angle_triangle(9, 40, 41) == True
