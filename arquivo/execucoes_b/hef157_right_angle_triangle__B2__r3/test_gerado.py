"""Testes gerados pela condição B2 (agente v2) para hef157_right_angle_triangle."""

import math

import pytest

from alvo import right_angle_triangle


def test_c1_r1():
    # [R1/normal] Triangulo retangulo classico 3-4-5 deve retornar True (exemplo da docstring)
    assert right_angle_triangle(3, 4, 5) == True


def test_c2_r1():
    # [R1/normal] Triangulo 1-2-3 nao e retangulo, deve retornar False (exemplo da docstring)
    assert right_angle_triangle(1, 2, 3) == False


def test_c3_r1():
    # [R1/normal] Triangulo retangulo 5-12-13 com hipotenusa na ultima posicao
    assert right_angle_triangle(5, 12, 13) == True


def test_c4_r1():
    # [R1/normal] Triangulo retangulo 6-8-10 (multiplo de 3-4-5)
    assert right_angle_triangle(6, 8, 10) == True


def test_c5_r1():
    # [R1/normal] Triangulo retangulo 8-15-17
    assert right_angle_triangle(8, 15, 17) == True


def test_c6_r1():
    # [R1/normal] Triangulo equilatero 2-2-2 nao tem angulo reto, deve retornar False
    assert right_angle_triangle(2, 2, 2) == False


def test_c7_r1():
    # [R1/normal] Triangulo isosceles 5-5-7 nao e retangulo
    assert right_angle_triangle(5, 5, 7) == False


def test_c8_r1():
    # [R1/normal] Triangulo escaleno 4-5-6 nao e retangulo (4^2+5^2=41 != 36)
    assert right_angle_triangle(4, 5, 6) == False


def test_c9_r1():
    # [R1/normal] Lados fora de ordem: 5-3-4 ainda forma triangulo retangulo
    assert right_angle_triangle(5, 3, 4) == True


def test_c10_r1():
    # [R1/normal] Ordem invertida 13-12-5 ainda e retangulo
    assert right_angle_triangle(13, 12, 5) == True


def test_c11_r1():
    # [R1/normal] Ordem com hipotenusa no meio: 4-5-3 e retangulo
    assert right_angle_triangle(4, 5, 3) == True


def test_c12_r1():
    # [R1/normal] Triangulo retangulo com lados nao inteiros: 1.5, 2, 2.5 (1.5^2+2^2=6.25=2.5^2)
    assert right_angle_triangle(1.5, 2, 2.5) == True


def test_c13_r1():
    # [R1/normal] Triangulo retangulo isosceles 1-1-sqrt(2) com hipotenusa irracional, valor real exato sqrt(2)
    assert right_angle_triangle(1, 1, float('1.4142135623730951')) == True


def test_c14_r1():
    # [R1/normal] Triangulo quase retangulo 3-4-5.1 nao e retangulo
    assert right_angle_triangle(3, 4, 5.1) == False


def test_c15_r1():
    # [R1/normal] Triangulo obtuso 2-3-4 nao e retangulo (4 < 2^2+3^2)
    assert right_angle_triangle(2, 3, 4) == False


def test_c16_r1():
    # [R1/normal] Triangulo agudo 4-5-5 nao e retangulo
    assert right_angle_triangle(4, 5, 5) == False


def test_c17_r1():
    # [R1/fronteira] Limite: quadrado da soma dos menores igual ao quadrado do maior (3-4-5) retorna True; com maior ligeiramente acima (3-4-5.0001) retorna False
    assert right_angle_triangle(3, 4, 5.0001) == False


def test_c18_r1():
    # [R1/fronteira] Limite inferior: triangulo retangulo degenerado com lados 0-0-0 nao representa triangulo valido de angulo reto (conforme regra, nao deve ser considerado retangulo)
    assert right_angle_triangle(0, 0, 0) == False


def test_c19_r1():
    # [R1/fronteira] Lados menores que o limite: 1-1-1 (equilatero unitario) retorna False
    assert right_angle_triangle(1, 1, 1) == False


def test_c20_r1():
    # [R1/normal] Triangulo retangulo com lados grandes 300-400-500
    assert right_angle_triangle(300, 400, 500) == True


def test_c21_r1():
    # [R1/normal] Triangulo retangulo 7-24-25 com hipotenusa na primeira posicao
    assert right_angle_triangle(25, 7, 24) == True


def test_c22_r1():
    # [R1/normal] Lados nao formam triangulo: 1-2-10 nao e retangulo
    assert right_angle_triangle(1, 2, 10) == False


def test_c23_r1():
    # [R1/invalida] Lado negativo nao corresponde a um triangulo valido; a regra nao define retorno, entao a entrada deve ser rejeitada com excecao de valor
    with pytest.raises(ValueError):
        right_angle_triangle(-3, 4, 5)
