"""Testes gerados pela condição B (agente) para hef041_car_race_collision."""

import math

import pytest

from alvo import car_race_collision


def test_c1_r1():
    # [R1/normal] Com 1 carro em cada direção, há exatamente 1 colisão (cada carro que vai para a direita cruza o carro que vai para a esquerda uma única vez).
    assert car_race_collision(1) == 1


def test_c2_r1():
    # [R1/normal] Com 2 carros em cada direção, cada carro de um conjunto colide com cada carro do outro conjunto: 2 x 2 = 4 colisões.
    assert car_race_collision(2) == 4


def test_c3_r1():
    # [R1/normal] Com 3 carros em cada direção, o número de colisões é 3 x 3 = 9, pois todo par (esquerda, direita) colide uma vez.
    assert car_race_collision(3) == 9


def test_c4_r1():
    # [R1/normal] Com 5 carros em cada direção, o número de colisões é 5 x 5 = 25.
    assert car_race_collision(5) == 25


def test_c5_r1():
    # [R1/fronteira] Com 0 carros em cada direção não há nenhum par que possa colidir: 0 colisões.
    assert car_race_collision(0) == 0


def test_c6_r1():
    # [R1/normal] Com 10 carros em cada direção, o número de colisões é 10 x 10 = 100, verificando o crescimento quadrático para entradas maiores.
    assert car_race_collision(10) == 100


def test_c7_r1():
    # [R1/normal] Com 100 carros em cada direção, o número de colisões é 100 x 100 = 10000.
    assert car_race_collision(100) == 10000
