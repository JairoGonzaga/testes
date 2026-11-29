"""Testes gerados pela condição B (agente) para hef157_right_angle_triangle."""

import math

import pytest

from alvo import right_angle_triangle


def test_c1_r1():
    # [R1/normal] Triângulo retângulo clássico 3-4-5 (ordem crescente) deve retornar True
    assert right_angle_triangle(3, 4, 5) == True


def test_c2_r1():
    # [R1/normal] Triângulo que não é retângulo (1, 2, 3 é degenerado e não forma triângulo retângulo) deve retornar False
    assert right_angle_triangle(1, 2, 3) == False


def test_c3_r1():
    # [R1/normal] Triângulo retângulo com hipotenusa não sendo o último argumento (4, 5, 3) deve retornar True, pois a ordem dos lados não importa
    assert right_angle_triangle(4, 5, 3) == True


def test_c4_r1():
    # [R1/normal] Triângulo retângulo com hipotenusa no primeiro argumento (5, 3, 4) deve retornar True
    assert right_angle_triangle(5, 3, 4) == True


def test_c5_r1():
    # [R1/normal] Triângulo equilátero (3, 3, 3) não tem ângulo de 90 graus e deve retornar False
    assert right_angle_triangle(3, 3, 3) == False


def test_c6_r1():
    # [R1/normal] Triângulo acutângulo (lados 4, 5, 6) não possui ângulo reto e deve retornar False
    assert right_angle_triangle(4, 5, 6) == False


def test_c7_r1():
    # [R1/normal] Triângulo obtusângulo (lados 2, 3, 4) não possui ângulo reto e deve retornar False
    assert right_angle_triangle(2, 3, 4) == False


def test_c8_r1():
    # [R1/normal] Triângulo retângulo com lados 5, 12, 13 deve retornar True
    assert right_angle_triangle(5, 12, 13) == True


def test_c9_r1():
    # [R1/normal] Triângulo retângulo com lados não inteiros 0.6, 0.8, 1.0 deve retornar True
    assert right_angle_triangle(0.6, 0.8, 1.0) == True


def test_c10_r1():
    # [R1/fronteira] Triângulo retângulo isósceles com catetos 1, 1 e hipotenusa sqrt(2) aproximada em ponto flutuante deve retornar True
    assert right_angle_triangle(1, 1, 1.4142135623730951) == True


def test_c11_r1():
    # [R1/fronteira] Lados que satisfazem a desigualdade triangular apenas no limite (1, 1, 2) são degenerados e não formam triângulo retângulo, deve retornar False
    assert right_angle_triangle(1, 1, 2) == False


def test_c12_r1():
    # [R1/fronteira] Lado zero não forma triângulo, logo não pode ser retângulo: (0, 3, 4) deve retornar False
    assert right_angle_triangle(0, 3, 4) == False


def test_c13_r1():
    # [R1/invalida] Lado negativo não forma triângulo: (-3, 4, 5) deve retornar False
    assert right_angle_triangle(-3, 4, 5) == False


def test_c14_r1():
    # [R1/invalida] Todos os lados nulos não formam triângulo: (0, 0, 0) deve retornar False
    assert right_angle_triangle(0, 0, 0) == False


def test_c15_r1():
    # [R1/invalida] Lados com valores grandes mantendo proporção pitagórica (3e10, 4e10, 5e10) deve retornar True
    assert right_angle_triangle(30000000000, 40000000000, 50000000000) == True
