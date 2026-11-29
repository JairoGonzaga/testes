"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef041_car_race_collision."""

import math

import pytest

from alvo import car_race_collision


def test_c1_r1():
    # [R1/normal] n=1: um carro em cada sentido se encontra uma vez
    r = car_race_collision(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] n=2: cada carro da esquerda cruza cada carro da direita, 2x2 colisões
    r = car_race_collision(2)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c3_r1():
    # [R1/normal] n=3: 3x3 pares de colisões
    r = car_race_collision(3)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c4_r1():
    # [R1/normal] n=4: 4x4 pares de colisões
    r = car_race_collision(4)
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c5_r1():
    # [R1/normal] n=5: 5x5 pares de colisões
    r = car_race_collision(5)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c6_r1():
    # [R1/normal] n=10: 10x10 pares de colisões
    r = car_race_collision(10)
    assert type(r).__name__ == 'int'
    assert r == 100


def test_c7_r1():
    # [R1/normal] n=7: valor ímpar intermediário
    r = car_race_collision(7)
    assert type(r).__name__ == 'int'
    assert r == 49


def test_c8_r1():
    # [R1/normal] n=20: valor maior, verifica crescimento quadrático
    r = car_race_collision(20)
    assert type(r).__name__ == 'int'
    assert r == 400


def test_c9_r1():
    # [R1/fronteira] n=0: nenhum carro em nenhum sentido, zero colisões
    r = car_race_collision(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] limite inferior logo acima de zero (n=1) já testado; aqui n passado como keyword
    r = car_race_collision(n=1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] n=0 passado como keyword, zero colisões
    r = car_race_collision(n=0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] n=2 passado como keyword, verifica equivalência posicional/nomeada
    r = car_race_collision(n=2)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c13_r1():
    # [R1/fronteira] n=6 passado como keyword
    r = car_race_collision(n=6)
    assert type(r).__name__ == 'int'
    assert r == 36


def test_c14_r1():
    # [R1/fronteira] n=9, vizinho de 10 para checar a fronteira superior do intervalo testado
    r = car_race_collision(9)
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c15_r1():
    # [R1/fronteira] n=11, vizinho acima de 10
    r = car_race_collision(11)
    assert type(r).__name__ == 'int'
    assert r == 121


def test_c16_r1():
    # [R1/fronteira] n=100, valor grande que ainda roda rápido (10000 colisões)
    r = car_race_collision(100)
    assert type(r).__name__ == 'int'
    assert r == 10000


def test_c17_r1():
    # [R1/invalida] n negativo: fora do domínio de contagem de carros, regras não definem resultado
    r = car_race_collision(-1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/invalida] n com tipo float não inteiro, fora do domínio de contagem
    r = car_race_collision(2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.25, rel=1e-06, abs=1e-06)
