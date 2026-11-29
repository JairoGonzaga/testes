"""Testes gerados pela condição B2 (agente v2) para hef021_rescale_to_unit."""

import math

import pytest

from alvo import rescale_to_unit


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista crescente uniforme é reescalada para [0, 0.25, 0.5, 0.75, 1.0]
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_c2_r1():
    # [R1/normal] Lista com exatamente dois elementos: o menor vira 0 e o maior vira 1
    assert rescale_to_unit([2.0, 4.0]) == [0.0, 1.0]


def test_c3_r1():
    # [R1/normal] Lista em ordem decrescente: o menor (último) vira 0 e o maior (primeiro) vira 1, preservando a ordem original
    assert rescale_to_unit([5.0, 4.0, 3.0, 2.0, 1.0]) == [1.0, 0.75, 0.5, 0.25, 0.0]


def test_c4_r1():
    # [R1/normal] Menor e maior valores nas posições do meio: transformação linear aplicada a cada elemento na posição correta
    assert rescale_to_unit([3.0, 1.0, 2.0]) == [1.0, 0.0, 0.5]


def test_c5_r1():
    # [R1/normal] Valores negativos: o mínimo negativo vira 0 e o máximo vira 1
    assert rescale_to_unit([-3.0, -1.0, 1.0, 3.0]) == [0.0, 1/3, 2/3, 1.0]


def test_c6_r1():
    # [R1/normal] Mistura de negativos e positivos com zero no meio: linearidade preservada
    assert rescale_to_unit([-10.0, 0.0, 10.0]) == [0.0, 0.5, 1.0]


def test_c7_r1():
    # [R1/normal] Valores fracionários pequenos: a transformação linear é exata para qualquer escala
    assert rescale_to_unit([0.1, 0.2, 0.3]) == [0.0, 0.5, 1.0]


def test_c8_r1():
    # [R1/normal] Valores grandes: a transformação é invariante à magnitude absoluta dos números
    assert rescale_to_unit([1000.0, 2000.0, 3000.0]) == [0.0, 0.5, 1.0]


def test_c9_r1():
    # [R1/normal] Elementos intermediários repetidos: valores iguais recebem o mesmo resultado escalado
    assert rescale_to_unit([1.0, 3.0, 3.0, 5.0]) == [0.0, 0.5, 0.5, 1.0]


def test_c10_r1():
    # [R1/normal] Lista de tamanho maior com valores inteiros em float: mínimo em 0, máximo em 1 e valores intermediários proporcionais
    assert rescale_to_unit([0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0]) == [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]


def test_c11_r1():
    # [R1/normal] Todos os elementos distintos em ordem não ordenada: mapeamento linear correto para cada posição
    assert rescale_to_unit([4.0, 1.0, 9.0, 2.0]) == [0.375, 0.0, 1.0, 0.125]


def test_c12_r1():
    # [R1/fronteira] Fronteira inferior do tamanho válido: exatamente dois elementos, ambos transformados nos extremos 0 e 1
    assert rescale_to_unit([-1.0, 1.0]) == [0.0, 1.0]


def test_c13_r1():
    # [R1/fronteira] Dois elementos com ordem invertida: o menor (segundo) vira 0 e o maior (primeiro) vira 1
    assert rescale_to_unit([10.0, -10.0]) == [1.0, 0.0]


def test_c14_r1():
    # [R1/fronteira] Mínimo e máximo nas extremidades da lista: confirma que o mapeamento para 0 e 1 independe da posição
    assert rescale_to_unit([0.0, 0.5, 1.0, 2.0, 4.0]) == [0.0, 0.125, 0.25, 0.5, 1.0]


def test_c15_r1():
    # [R1/fronteira] Valores de ponto flutuante muito próximos entre si: a transformação continua linear e os extremos são 0 e 1
    assert rescale_to_unit([1.0, 1.0000001]) == [0.0, 1.0]


def test_c16_r1():
    # [R1/normal] Número de elementos par com valores repetidos: resultado proporcional à distância ao mínimo
    assert rescale_to_unit([0.0, 1.0, 1.0, 4.0]) == [0.0, 0.25, 0.25, 1.0]


def test_c17_r1():
    # [R1/normal] Lista de tamanho médio com valores espalhados: confirma o cálculo para mais elementos
    assert rescale_to_unit([2.0, 8.0, 4.0, 6.0, 10.0, 0.0]) == [0.2, 0.8, 0.4, 0.6, 1.0, 0.0]


def test_c18_r1():
    # [R1/normal] Valores com mínimo e máximo ambos negativos: a transformação ainda mapeia para o intervalo [0, 1]
    assert rescale_to_unit([-5.0, -3.0, -1.0]) == [0.0, 0.5, 1.0]


def test_c19_r1():
    # [R1/normal] Lista com valores muito pequenos e muito grandes juntos: o escalonamento depende apenas da razão entre as diferenças
    assert rescale_to_unit([1e-6, 1e6]) == [0.0, 1.0]


def test_c20_r1():
    # [R1/fronteira] Lista com três elementos onde o do meio é o mínimo: o mínimo vira 0 mesmo fora das extremidades
    assert rescale_to_unit([5.0, 0.0, 10.0]) == [0.5, 0.0, 1.0]


def test_c21_r1():
    # [R1/invalida] Lista com um único elemento viola a pré-condição de no mínimo dois elementos
    with pytest.raises(ValueError):
        rescale_to_unit([5.0])


def test_c22_r1():
    # [R1/invalida] Lista vazia viola a pré-condição de no mínimo dois elementos
    with pytest.raises(ValueError):
        rescale_to_unit([])
