"""Testes gerados pela condição B2 (agente v2) para hef041_car_race_collision."""

import math

import pytest

from alvo import car_race_collision


def test_c1_r1():
    # [R1/normal] n=1: um carro em cada sentido colide uma vez
    assert car_race_collision(1) == 1


def test_c2_r1():
    # [R1/normal] n=2: cada carro da direita para esquerda colide com cada carro da esquerda para direita, totalizando 4 colisões
    assert car_race_collision(2) == 4


def test_c3_r1():
    # [R1/normal] n=3: 3x3 = 9 colisões
    assert car_race_collision(3) == 9


def test_c4_r1():
    # [R1/normal] n=4: 4x4 = 16 colisões
    assert car_race_collision(4) == 16


def test_c5_r1():
    # [R1/normal] n=5: 5x5 = 25 colisões
    assert car_race_collision(5) == 25


def test_c6_r1():
    # [R1/normal] n=10: 10x10 = 100 colisões
    assert car_race_collision(10) == 100


def test_c7_r1():
    # [R1/normal] n=7: 7x7 = 49 colisões
    assert car_race_collision(7) == 49


def test_c8_r1():
    # [R1/normal] n=100: 100x100 = 10000 colisões, verifica escala
    assert car_race_collision(100) == 10000


def test_c9_r1():
    # [R1/normal] n=1000: 1000x1000 = 1000000 colisões
    assert car_race_collision(1000) == 1000000


def test_c10_r1():
    # [R1/fronteira] n=0: sem carros, nenhuma colisão
    assert car_race_collision(0) == 0


def test_c11_r1():
    # [R1/fronteira] limite inferior: n=1 é o menor número positivo de carros por sentido
    assert car_race_collision(1) == 1


def test_c12_r1():
    # [R1/fronteira] transição entre n=1 e n=2 confirma crescimento quadrático e não linear
    assert car_race_collision(2) == 4


def test_c13_r1():
    # [R1/normal] n=20: 20x20 = 400 colisões
    assert car_race_collision(20) == 400


def test_c14_r1():
    # [R1/normal] n=50: 50x50 = 2500 colisões
    assert car_race_collision(50) == 2500


def test_c15_r1():
    # [R1/normal] n=6: 6x6 = 36 colisões
    assert car_race_collision(6) == 36


def test_c16_r1():
    # [R1/normal] n=8: 8x8 = 64 colisões
    assert car_race_collision(8) == 64


def test_c17_r1():
    # [R1/normal] n=9: 9x9 = 81 colisões
    assert car_race_collision(9) == 81


def test_c18_r1():
    # [R1/normal] n=12: 12x12 = 144 colisões
    assert car_race_collision(12) == 144


def test_c19_r1():
    # [R1/normal] n grande (10**4): 10**8 colisões, verifica que não há limite de implementação
    assert car_race_collision(10000) == 100000000


def test_c20_r1():
    # [R1/normal] n=30: 30x30 = 900 colisões
    assert car_race_collision(30) == 900


def test_c21_r1():
    # [R1/invalida] n negativo não tem significado físico para número de carros; a especificação não define retorno, então espera-se rejeição com ValueError
    with pytest.raises(ValueError):
        car_race_collision(-1)


def test_c22_r1():
    # [R1/invalida] n não inteiro (float) é entrada inválida para contagem de carros
    with pytest.raises(TypeError):
        car_race_collision(2.5)
