"""Testes gerados pela condição B (agente) para hef157_right_angle_triangle."""

import math

import pytest

from alvo import right_angle_triangle


def test_c1_r1():
    # [R1/normal] Triângulo retângulo clássico 3-4-5 (ordem crescente) deve retornar True
    assert right_angle_triangle(3, 4, 5) == True


def test_c2_r1():
    # [R1/normal] Triângulo que não é retângulo (1, 2, 3 não forma triângulo válido) deve retornar False conforme exemplo da docstring
    assert right_angle_triangle(1, 2, 3) == False


def test_c3_r1():
    # [R1/normal] Triângulo retângulo com a hipotenusa não sendo o último argumento: 5, 3, 4 deve retornar True independentemente da ordem
    assert right_angle_triangle(5, 3, 4) == True


def test_c4_r1():
    # [R1/normal] Triângulo retângulo com hipotenusa no meio: 4, 5, 3 deve retornar True
    assert right_angle_triangle(4, 5, 3) == True


def test_c5_r1():
    # [R1/normal] Triângulo equilátero (3, 3, 3) não possui ângulo de 90 graus e deve retornar False
    assert right_angle_triangle(3, 3, 3) == False


def test_c6_r1():
    # [R1/normal] Triângulo acutângulo válido (4, 5, 6) não possui ângulo reto e deve retornar False
    assert right_angle_triangle(4, 5, 6) == False


def test_c7_r1():
    # [R1/normal] Triângulo obtusângulo válido (2, 3, 4) não possui ângulo reto e deve retornar False
    assert right_angle_triangle(2, 3, 4) == False


def test_c8_r1():
    # [R1/normal] Triângulo retângulo com lados não inteiros (0.6, 0.8, 1.0) deve retornar True
    assert right_angle_triangle(0.6, 0.8, 1.0) == True


def test_c9_r1():
    # [R1/normal] Triângulo retângulo de lados grandes (5, 12, 13) deve retornar True
    assert right_angle_triangle(5, 12, 13) == True


def test_c10_r1():
    # [R1/fronteira] Lado com comprimento zero não forma triângulo válido, logo não pode ser retângulo: deve retornar False
    assert right_angle_triangle(0, 4, 5) == False


def test_c11_r1():
    # [R1/fronteira] Lados que satisfazem Pitágoras mas são degenerados (3, 4, 7 não forma triângulo, desigualdade triangular violada) deve retornar False
    assert right_angle_triangle(3, 4, 7) == False


def test_c12_r1():
    # [R1/fronteira] Triângulo com soma de dois lados igual ao terceiro (1, 1, 2), degenerado, deve retornar False
    assert right_angle_triangle(1, 1, 2) == False


def test_c13_r1():
    # [R1/fronteira] Lado negativo não forma triângulo válido: deve retornar False
    assert right_angle_triangle(-3, 4, 5) == False


def test_c14_r1():
    # [R1/fronteira] Todos os lados zero não formam triângulo: deve retornar False
    assert right_angle_triangle(0, 0, 0) == False
