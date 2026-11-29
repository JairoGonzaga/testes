"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef041_car_race_collision."""

import math

import pytest

from alvo import car_race_collision


def test_c1_r1():
    # [R1/normal] n=1: um carro em cada sentido se cruzam uma vez
    r = car_race_collision(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] n=2: cada carro da esquerda cruza cada carro da direita
    r = car_race_collision(2)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c3_r1():
    # [R1/normal] n=3: produto cartesiano de 3 por 3 colisões
    r = car_race_collision(3)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c4_r1():
    # [R1/normal] n=4 com valor intermediário pequeno
    r = car_race_collision(4)
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c5_r1():
    # [R1/normal] n=5 com valor intermediário pequeno
    r = car_race_collision(5)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c6_r1():
    # [R1/normal] n=10 para verificar crescimento quadrático
    r = car_race_collision(10)
    assert type(r).__name__ == 'int'
    assert r == 100


def test_c7_r1():
    # [R1/normal] n=7 com valor ímpar pequeno
    r = car_race_collision(7)
    assert type(r).__name__ == 'int'
    assert r == 49


def test_c8_r1():
    # [R1/normal] chamada com argumento nomeado n
    r = car_race_collision(n=3)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c9_r1():
    # [R1/fronteira] limite inferior n=0: nenhum carro, nenhuma colisão
    r = car_race_collision(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/normal] n=6 para confirmar a fórmula em outro valor par
    r = car_race_collision(6)
    assert type(r).__name__ == 'int'
    assert r == 36


def test_c13_r1():
    # [R1/normal] n=8 para confirmar a fórmula em valor maior
    r = car_race_collision(8)
    assert type(r).__name__ == 'int'
    assert r == 64


def test_c14_r1():
    # [R1/normal] n=9 com valor ímpar intermediário
    r = car_race_collision(9)
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c15_r1():
    # [R1/normal] n=12 para verificar consistência em valor maior
    r = car_race_collision(12)
    assert type(r).__name__ == 'int'
    assert r == 144


def test_c16_r1():
    # [R1/normal] n=20 para verificar consistência em valor de ordem de dezenas
    r = car_race_collision(20)
    assert type(r).__name__ == 'int'
    assert r == 400


def test_c17_r1():
    # [R1/invalida] n negativo: fora do domínio de contagem de carros
    r = car_race_collision(-1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/invalida] n não inteiro (float): fora do domínio int
    r = car_race_collision(2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.25, rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/fronteira] n=11 valor ímpar logo acima de 10
    r = car_race_collision(11)
    assert type(r).__name__ == 'int'
    assert r == 121


def test_c22_r1():
    # [R1/normal] n=15 valor ímpar intermediário
    r = car_race_collision(15)
    assert type(r).__name__ == 'int'
    assert r == 225


def test_c23_r1():
    # [R1/normal] n=16 valor par potência de dois
    r = car_race_collision(16)
    assert type(r).__name__ == 'int'
    assert r == 256
