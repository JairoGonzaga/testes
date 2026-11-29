"""Testes gerados pela condição B2 (agente v2) para hef021_rescale_to_unit."""

import math

import pytest

from alvo import rescale_to_unit


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista crescente uniforme vira 0.0, 0.25, 0.5, 0.75, 1.0
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_c2_r1():
    # [R1/normal] Menor valor vira 0 e maior vira 1 em lista de dois elementos
    assert rescale_to_unit([2.0, 4.0]) == [0.0, 1.0]


def test_c3_r1():
    # [R1/normal] Lista de dois elementos já em ordem inversa: menor vira 0 e maior vira 1
    assert rescale_to_unit([10.0, -10.0]) == [1.0, 0.0]


def test_c4_r1():
    # [R1/normal] Valores negativos: a transformação linear leva o mínimo a 0 e o máximo a 1
    assert rescale_to_unit([-5.0, -3.0, -1.0]) == [0.0, 0.5, 1.0]


def test_c5_r1():
    # [R1/normal] Lista mista com negativos e positivos
    assert rescale_to_unit([-1.0, 0.0, 1.0]) == [0.0, 0.5, 1.0]


def test_c6_r1():
    # [R1/normal] Valores não ordenados: a posição de cada elemento é preservada na saída
    assert rescale_to_unit([3.0, 1.0, 2.0]) == [1.0, 0.0, 0.5]


def test_c7_r1():
    # [R1/normal] Lista com valores repetidos, incluindo mínimo e máximo repetidos
    assert rescale_to_unit([1.0, 1.0, 3.0, 3.0]) == [0.0, 0.0, 1.0, 1.0]


def test_c8_r1():
    # [R1/normal] Valores fracionários com resultado exato determinado pela transformação linear
    assert rescale_to_unit([0.5, 1.0, 2.0]) == [0.0, 0.3333333333333333, 1.0]


def test_c9_r1():
    # [R1/normal] Lista com elementos inteiros em JSON; resultado deve ser de ponto flutuante normalizado
    assert rescale_to_unit([0, 5, 10]) == [0.0, 0.5, 1.0]


def test_c10_r1():
    # [R1/normal] Escala grande: mínimo 0 e máximo 1000 com valores intermediários
    assert rescale_to_unit([0.0, 250.0, 500.0, 1000.0]) == [0.0, 0.25, 0.5, 1.0]


def test_c11_r1():
    # [R1/normal] Deslocamento: lista com mínimo não nulo é deslocada e escalada para [0,1]
    assert rescale_to_unit([100.0, 150.0, 200.0]) == [0.0, 0.5, 1.0]


def test_c12_r1():
    # [R1/normal] Lista com muitos elementos crescentes uniformes
    assert rescale_to_unit([0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0]) == [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]


def test_c13_r1():
    # [R1/fronteira] Fronteira mínima: exatamente dois elementos iguais não é caso válido pela regra de intervalo; aqui testa-se dois elementos distintos próximos
    assert rescale_to_unit([1.0, 1.000001]) == [0.0, 1.0]


def test_c14_r1():
    # [R1/fronteira] Fronteira: dois elementos, o mínimo deve ser 0 e o máximo 1 independentemente da ordem
    assert rescale_to_unit([1.0, 0.0]) == [1.0, 0.0]


def test_c15_r1():
    # [R1/fronteira] Fronteira: mínimo e máximo ocupam as duas extremidades, com valores intermediários exatos
    assert rescale_to_unit([-2.0, 0.0, 2.0]) == [0.0, 0.5, 1.0]


def test_c16_r1():
    # [R1/normal] Valores próximos de zero com sinal misto
    assert rescale_to_unit([-0.5, 0.0, 0.5]) == [0.0, 0.5, 1.0]


def test_c17_r1():
    # [R1/normal] Vários valores intermediários com proporções exatas de 1/3 e 2/3
    assert rescale_to_unit([0.0, 3.0, 6.0, 9.0]) == [0.0, 0.3333333333333333, 0.6666666666666666, 1.0]


def test_c18_r1():
    # [R1/normal] Lista com grandes magnitudes e mínimo negativo
    assert rescale_to_unit([-1000.0, 0.0, 1000.0]) == [0.0, 0.5, 1.0]


def test_c19_r1():
    # [R1/normal] Ordem aleatória com quatro elementos distintos
    assert rescale_to_unit([7.0, 2.0, 9.0, 4.0]) == [0.2, 0.0, 1.0, 0.4]


def test_c20_r1():
    # [R1/normal] Lista de dois elementos com valores negativos
    assert rescale_to_unit([-4.0, -2.0]) == [0.0, 1.0]


def test_c21_r1():
    # [R1/invalida] Lista vazia viola a pré-condição de ter pelo menos dois elementos
    with pytest.raises(ValueError):
        rescale_to_unit([])


def test_c22_r1():
    # [R1/invalida] Lista com apenas um elemento viola a pré-condição de ter pelo menos dois elementos
    with pytest.raises(ValueError):
        rescale_to_unit([5.0])
