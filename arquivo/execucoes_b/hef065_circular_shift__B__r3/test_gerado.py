"""Testes gerados pela condição B (agente) para hef065_circular_shift."""

import math

import pytest

from alvo import circular_shift


def test_c1_r1():
    # [R1/normal] Deslocamento de 1 posição em um número de dois dígitos inverte os dígitos (exemplo da docstring)
    assert circular_shift(12, 1) == '21'


def test_c2_r1():
    # [R1/normal] Deslocamento igual ao número de dígitos retorna os dígitos na mesma ordem (exemplo da docstring)
    assert circular_shift(12, 2) == '12'


def test_c3_r1():
    # [R1/normal] Deslocamento de 1 posição em número de três dígitos rotaciona os dígitos para a direita
    assert circular_shift(123, 1) == '312'


def test_c4_r1():
    # [R1/normal] Deslocamento de 2 posições em número de três dígitos rotaciona os dígitos para a direita duas vezes
    assert circular_shift(123, 2) == '231'


def test_c5_r1():
    # [R1/fronteira] Deslocamento igual ao número de dígitos (3) retorna a mesma sequência de dígitos
    assert circular_shift(123, 3) == '123'


def test_c6_r1():
    # [R1/fronteira] Deslocamento maior que o número de dígitos retorna os dígitos invertidos (shift=4 > 3 dígitos)
    assert circular_shift(123, 4) == '321'


def test_c7_r1():
    # [R1/fronteira] Deslocamento muito maior que o número de dígitos retorna os dígitos invertidos
    assert circular_shift(12, 10) == '21'


def test_c8_r1():
    # [R1/fronteira] Número de um único dígito com deslocamento 1 (igual ao número de dígitos) retorna o próprio dígito
    assert circular_shift(7, 1) == '7'


def test_c9_r1():
    # [R1/fronteira] Número de um único dígito com deslocamento maior que 1 retorna o dígito reverso (o mesmo dígito)
    assert circular_shift(7, 5) == '7'


def test_c10_r1():
    # [R1/fronteira] Deslocamento zero mantém a ordem original dos dígitos
    assert circular_shift(12, 0) == '12'
