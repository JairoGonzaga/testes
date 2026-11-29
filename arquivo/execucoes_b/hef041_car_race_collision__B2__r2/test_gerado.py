"""Testes gerados pela condição B2 (agente v2) para hef041_car_race_collision."""

import math

import pytest

from alvo import car_race_collision


def test_c1_r1():
    # [R1/normal] n=1: um carro em cada sentido colide uma vez
    assert car_race_collision(1) == 1


def test_c2_r1():
    # [R1/normal] n=2: cada carro da esquerda colide com cada carro da direita, total 4
    assert car_race_collision(2) == 4


def test_c3_r1():
    # [R1/normal] n=3: total n*n colisões = 9
    assert car_race_collision(3) == 9


def test_c4_r1():
    # [R1/normal] n=4: total n*n = 16
    assert car_race_collision(4) == 16


def test_c5_r1():
    # [R1/normal] n=5: total n*n = 25
    assert car_race_collision(5) == 25


def test_c6_r1():
    # [R1/normal] n=10: total n*n = 100
    assert car_race_collision(10) == 100


def test_c7_r1():
    # [R1/normal] n=7: total n*n = 49
    assert car_race_collision(7) == 49


def test_c8_r1():
    # [R1/normal] n=100: total n*n = 10000
    assert car_race_collision(100) == 10000


def test_c9_r1():
    # [R1/normal] n=1000: total n*n = 1000000 (carros sem colisão de parada, contagem exata)
    assert car_race_collision(1000) == 1000000


def test_c10_r1():
    # [R1/fronteira] n=0: sem carros, nenhuma colisão
    assert car_race_collision(0) == 0


def test_c11_r1():
    # [R1/fronteira] n=1 é o menor valor positivo: resultado 1, não 0
    assert car_race_collision(1) == 1


def test_c12_r1():
    # [R1/fronteira] n=2 logo após o limite inferior: 4 colisões, não 2
    assert car_race_collision(2) == 4


def test_c13_r1():
    # [R1/normal] n=6: total n*n = 36
    assert car_race_collision(6) == 36


def test_c14_r1():
    # [R1/normal] n=8: total n*n = 64
    assert car_race_collision(8) == 64


def test_c15_r1():
    # [R1/normal] n=9: total n*n = 81
    assert car_race_collision(9) == 81


def test_c16_r1():
    # [R1/normal] n=20: total n*n = 400
    assert car_race_collision(20) == 400


def test_c17_r1():
    # [R1/normal] n=50: total n*n = 2500
    assert car_race_collision(50) == 2500


def test_c18_r1():
    # [R1/normal] n=12: total n*n = 144
    assert car_race_collision(12) == 144


def test_c19_r1():
    # [R1/normal] n=15: total n*n = 225
    assert car_race_collision(15) == 225


def test_c20_r1():
    # [R1/normal] n=30: total n*n = 900
    assert car_race_collision(30) == 900


def test_c21_r1():
    # [R1/fronteira] n=-1: valor negativo fora do domínio de contagem de carros
    with pytest.raises(ValueError):
        car_race_collision(-1)
