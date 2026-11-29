"""Testes gerados pela condição B (agente) para hef157_right_angle_triangle."""

import math

import pytest

from alvo import right_angle_triangle


def test_c1_r1():
    # [R1/normal] Terna pitagórica clássica (3,4,5) forma triângulo retângulo, independentemente da ordem dos lados maior no fim
    assert right_angle_triangle(3, 4, 5) == True


def test_c2_r1():
    # [R1/normal] Triângulo não retângulo com lados 1,2,3 não forma triângulo retângulo
    assert right_angle_triangle(1, 2, 3) == False


def test_c3_r1():
    # [R1/normal] Ordem dos argumentos não altera o resultado: hipotenusa no primeiro argumento
    assert right_angle_triangle(5, 3, 4) == True


def test_c4_r1():
    # [R1/normal] Ordem dos argumentos: hipotenusa no segundo argumento
    assert right_angle_triangle(4, 5, 3) == True


def test_c5_r1():
    # [R1/normal] Outra terna pitagórica (5,12,13) com hipotenusa no fim
    assert right_angle_triangle(5, 12, 13) == True


def test_c6_r1():
    # [R1/normal] Triângulo equilátero não é retângulo
    assert right_angle_triangle(1, 1, 1) == False


def test_c7_r1():
    # [R1/normal] Triângulo isósceles com lados 1,1,2 (degenerado, soma dos menores igual ao maior) não é retângulo
    assert right_angle_triangle(1, 1, 2) == False


def test_c8_r1():
    # [R1/normal] Triângulo acutângulo (lados 4,5,6) não é retângulo
    assert right_angle_triangle(4, 5, 6) == False


def test_c9_r1():
    # [R1/normal] Triângulo obtusângulo (lados 2,3,4) não é retângulo
    assert right_angle_triangle(2, 3, 4) == False


def test_c10_r1():
    # [R1/normal] Triângulo retângulo com lados não inteiros (1.5, 2, 2.5)
    assert right_angle_triangle(1.5, 2, 2.5) == True


def test_c11_r1():
    # [R1/normal] Triângulo retângulo com lados em escala maior (6,8,10)
    assert right_angle_triangle(6, 8, 10) == True


def test_c12_r1():
    # [R1/normal] Lados quase retângulos, mas não exatamente: (3,4,5.1) não forma ângulo reto
    assert right_angle_triangle(3, 4, 5.1) == False


def test_c13_r1():
    # [R1/fronteira] Lados zero: não formam triângulo, logo não é retângulo
    assert right_angle_triangle(0, 0, 0) == False


def test_c14_r1():
    # [R1/fronteira] Lado zero com outros dois lados iguais: não forma triângulo válido, retorna False
    assert right_angle_triangle(0, 3, 4) == False
