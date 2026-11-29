"""Testes gerados pela condição B (agente) para hef041_car_race_collision."""

import math

import pytest

from alvo import car_race_collision


def test_c1_r1():
    # [R1/normal] Com n=1 há um carro em cada sentido; eles se cruzam uma única vez, gerando 1 colisão
    assert car_race_collision(1) == 1


def test_c2_r1():
    # [R1/normal] Com n=2, cada carro que vai da esquerda para a direita cruza os 2 carros que vão da direita para a esquerda, totalizando 4 colisões
    assert car_race_collision(2) == 4


def test_c3_r1():
    # [R1/normal] Com n=3, o total de colisões é n×n = 9, pois cada um dos 3 carros de um sentido cruza cada um dos 3 carros do sentido oposto
    assert car_race_collision(3) == 9


def test_c4_r1():
    # [R1/normal] Com n=5, o total de colisões é 25, confirmando a relação n×n para outro valor
    assert car_race_collision(5) == 25


def test_c5_r1():
    # [R1/fronteira] Com n=0 não há carros em nenhum sentido, portanto não há colisões
    assert car_race_collision(0) == 0


def test_c6_r1():
    # [R1/normal] Com n grande, o resultado continua seguindo n×n sem limite de overflow na contagem
    assert car_race_collision(1000) == 1000000
