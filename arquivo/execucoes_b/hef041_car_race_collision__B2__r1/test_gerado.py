"""Testes gerados pela condição B2 (agente v2) para hef041_car_race_collision."""

import math

import pytest

from alvo import car_race_collision


def test_c1_r1():
    # [R1/normal] Com 1 carro em cada sentido, há exatamente 1 colisão
    assert car_race_collision(1) == 1


def test_c2_r1():
    # [R1/normal] Com 2 carros em cada sentido, cada carro da esquerda para a direita colide com cada carro da direita para a esquerda: 2x2 = 4 colisões
    assert car_race_collision(2) == 4


def test_c3_r1():
    # [R1/normal] Com 3 carros em cada sentido, o total de pares é 3x3 = 9
    assert car_race_collision(3) == 9


def test_c4_r1():
    # [R1/normal] Com 4 carros em cada sentido, o total de pares é 4x4 = 16
    assert car_race_collision(4) == 16


def test_c5_r1():
    # [R1/normal] Com 5 carros em cada sentido, o total de pares é 5x5 = 25
    assert car_race_collision(5) == 25


def test_c6_r1():
    # [R1/normal] Com 10 carros em cada sentido, o total de pares é 10x10 = 100
    assert car_race_collision(10) == 100


def test_c7_r1():
    # [R1/normal] Com 7 carros em cada sentido, o total de pares é 7x7 = 49
    assert car_race_collision(7) == 49


def test_c8_r1():
    # [R1/normal] Com 6 carros em cada sentido, o total de pares é 6x6 = 36
    assert car_race_collision(6) == 36


def test_c9_r1():
    # [R1/normal] Com 20 carros em cada sentido, o total de pares é 20x20 = 400
    assert car_race_collision(20) == 400


def test_c10_r1():
    # [R1/normal] Com 100 carros em cada sentido, o total de pares é 100x100 = 10000
    assert car_race_collision(100) == 10000


def test_c11_r1():
    # [R1/normal] Com 1000 carros em cada sentido, o total de pares é 1000x1000 = 1000000
    assert car_race_collision(1000) == 1000000


def test_c12_r1():
    # [R1/normal] Entrada grande: 10**6 carros em cada sentido geram 10**12 colisões
    assert car_race_collision(10**6) == 10**12


def test_c13_r1():
    # [R1/fronteira] Valor-limite inferior: n = 0 (nenhum carro em nenhum sentido) resulta em zero colisões
    assert car_race_collision(0) == 0


def test_c14_r1():
    # [R1/fronteira] Valor-limite logo acima de zero: n = 1 é o menor caso com colisão
    assert car_race_collision(1) == 1


def test_c15_r1():
    # [R1/fronteira] Entrada com n = 2 confirma o crescimento quadrático na fronteira seguinte
    assert car_race_collision(2) == 4


def test_c16_r1():
    # [R1/normal] Com 8 carros em cada sentido, o total de pares é 8x8 = 64
    assert car_race_collision(8) == 64


def test_c17_r1():
    # [R1/normal] Com 9 carros em cada sentido, o total de pares é 9x9 = 81
    assert car_race_collision(9) == 81


def test_c18_r1():
    # [R1/normal] Com 50 carros em cada sentido, o total de pares é 50x50 = 2500
    assert car_race_collision(50) == 2500


def test_c19_r1():
    # [R1/normal] Com 500 carros em cada sentido, o total de pares é 500x500 = 250000
    assert car_race_collision(500) == 250000


def test_c20_r1():
    # [R1/normal] Com 12 carros em cada sentido, o total de pares é 12x12 = 144
    assert car_race_collision(12) == 144


def test_c21_r1():
    # [R1/invalida] Número de carros negativo não tem significado físico; a função deve rejeitar a entrada
    with pytest.raises(ValueError):
        car_race_collision(-1)


def test_c22_r1():
    # [R1/invalida] Número de carros negativo de maior magnitude também deve ser rejeitado
    with pytest.raises(ValueError):
        car_race_collision(-5)
