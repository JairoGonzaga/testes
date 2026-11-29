"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef041_car_race_collision."""

import math

import pytest

from alvo import car_race_collision


def test_c1_r1():
    # [R1/normal] n=1: um carro em cada sentido se cruza uma vez
    r = car_race_collision(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] n=2: cada carro de um sentido cruza cada carro do outro sentido, 2x2=4 colisões
    r = car_race_collision(2)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c3_r1():
    # [R1/normal] n=3: 3x3=9 colisões
    r = car_race_collision(3)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c4_r1():
    # [R1/normal] n=4: 4x4=16 colisões
    r = car_race_collision(4)
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c5_r1():
    # [R1/normal] n=5: 5x5=25 colisões
    r = car_race_collision(5)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c6_r1():
    # [R1/normal] n=10: 10x10=100 colisões, valor de dezena
    r = car_race_collision(10)
    assert type(r).__name__ == 'int'
    assert r == 100


def test_c7_r1():
    # [R1/normal] n=7: 7x7=49 colisões, valor ímpar intermediário
    r = car_race_collision(7)
    assert type(r).__name__ == 'int'
    assert r == 49


def test_c8_r1():
    # [R1/normal] n=20: 20x20=400 colisões, valor maior
    r = car_race_collision(20)
    assert type(r).__name__ == 'int'
    assert r == 400


def test_c9_r1():
    # [R1/normal] n passado como keyword argument, confirmando a assinatura
    r = car_race_collision(n=6)
    assert type(r).__name__ == 'int'
    assert r == 36


def test_c10_r1():
    # [R1/fronteira] limite inferior n=0: nenhum carro, nenhuma colisão
    r = car_race_collision(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] n=9, valor logo antes de 10, para checar a fronteira de dígitos
    r = car_race_collision(9)
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c14_r1():
    # [R1/fronteira] n=11, valor logo após 10
    r = car_race_collision(11)
    assert type(r).__name__ == 'int'
    assert r == 121


def test_c15_r1():
    # [R1/fronteira] n=12, par de valores vizinhos próximos a dezenas
    r = car_race_collision(12)
    assert type(r).__name__ == 'int'
    assert r == 144


def test_c16_r1():
    # [R1/normal] n=15, valor intermediário com resultado 225
    r = car_race_collision(15)
    assert type(r).__name__ == 'int'
    assert r == 225


def test_c17_r1():
    # [R1/normal] n=50, valor maior para verificar escala do resultado
    r = car_race_collision(50)
    assert type(r).__name__ == 'int'
    assert r == 2500


def test_c18_r1():
    # [R1/normal] n=100, valor grande para checar 100x100=10000
    r = car_race_collision(100)
    assert type(r).__name__ == 'int'
    assert r == 10000


def test_c19_r1():
    # [R1/invalida] n negativo: fora do domínio, não há carros, regra não define comportamento
    r = car_race_collision(-1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/invalida] n não inteiro (float), fora do tipo declarado int
    r = car_race_collision(2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.25, rel=1e-06, abs=1e-06)
