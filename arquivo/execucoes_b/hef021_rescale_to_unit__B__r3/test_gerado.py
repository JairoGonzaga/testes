"""Testes gerados pela condição B (agente) para hef021_rescale_to_unit."""

import math

import pytest

from alvo import rescale_to_unit


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista crescente de inteiros-float é reescalada linearmente para [0, 1]
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_c2_r1():
    # [R1/fronteira] Lista com exatamente dois elementos: o menor vira 0 e o maior vira 1
    assert rescale_to_unit([2.0, 10.0]) == [0.0, 1.0]


def test_c3_r1():
    # [R1/normal] Lista em ordem decrescente: o menor (último) deve virar 0 e o maior (primeiro) deve virar 1, preservando a ordem original dos elementos
    assert rescale_to_unit([5.0, 3.0, 1.0]) == [1.0, 0.5, 0.0]


def test_c4_r1():
    # [R1/normal] Menor e maior aparecem no meio da lista; a posição de cada elemento é preservada na saída
    assert rescale_to_unit([3.0, 1.0, 4.0, 2.0]) == [0.6666666666666666, 0.0, 1.0, 0.3333333333333333]


def test_c5_r1():
    # [R1/normal] Valores negativos são tratados pela mesma transformação linear: menor vira 0 e maior vira 1
    assert rescale_to_unit([-3.0, -1.0, 1.0, 3.0]) == [0.0, 0.3333333333333333, 0.6666666666666666, 1.0]


def test_c6_r1():
    # [R1/fronteira] Elementos repetidos do menor e do maior: todas as ocorrências do mínimo viram 0 e do máximo viram 1
    assert rescale_to_unit([1.0, 1.0, 2.0, 2.0]) == [0.0, 0.0, 1.0, 1.0]


def test_c7_r1():
    # [R1/normal] Entrada com inteiros Python: o resultado deve continuar sendo a transformação linear para [0, 1]
    assert rescale_to_unit([10, 20, 30]) == [0.0, 0.5, 1.0]
