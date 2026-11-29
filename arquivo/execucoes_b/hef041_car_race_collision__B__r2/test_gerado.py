"""Testes gerados pela condição B (agente) para hef041_car_race_collision."""

import math

import pytest

from alvo import car_race_collision


def test_c1_r1():
    # [R1/normal] Com 1 carro em cada direção, há exatamente 1 colisão (cada carro da esquerda cruza cada carro da direita uma vez).
    assert car_race_collision(1) == 1


def test_c2_r1():
    # [R1/normal] Com 2 carros em cada direção, cada par (esquerda, direita) colide uma vez: 2*2 = 4 colisões.
    assert car_race_collision(2) == 4


def test_c3_r1():
    # [R1/normal] Com 3 carros em cada direção, o número de pares colidindo é 3*3 = 9.
    assert car_race_collision(3) == 9


def test_c4_r1():
    # [R1/normal] Com 5 carros em cada direção, o número de colisões é 5*5 = 25.
    assert car_race_collision(5) == 25


def test_c5_r1():
    # [R1/normal] Com 10 carros em cada direção, o número de colisões é 10*10 = 100.
    assert car_race_collision(10) == 100


def test_c6_r1():
    # [R1/fronteira] Sem carros em nenhuma direção, não há colisões (limite inferior do domínio natural).
    assert car_race_collision(0) == 0


def test_c7_r1():
    # [R1/normal] Os carros são infinitamente resistentes e continuam em sua trajetória; logo o resultado cresce quadraticamente, não se limita a um por carro (valor grande para verificar escala).
    assert car_race_collision(100) == 10000
