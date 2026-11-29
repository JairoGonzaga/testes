"""Testes gerados pela condição B (agente) para hef065_circular_shift."""

import math

import pytest

from alvo import circular_shift


def test_c1_r1():
    # [R1/normal] Deslocamento de 1 posição em um número de 2 dígitos inverte os dígitos conforme o exemplo da docstring
    assert circular_shift(12, 1) == '21'


def test_c2_r1():
    # [R1/normal] Deslocamento igual ao número de dígitos (2) retorna os dígitos na mesma ordem, conforme o exemplo da docstring
    assert circular_shift(12, 2) == '12'


def test_c3_r1():
    # [R1/normal] Deslocamento de 1 posição em um número de 3 dígitos move o último dígito para a frente
    assert circular_shift(123, 1) == '312'


def test_c4_r1():
    # [R1/normal] Deslocamento de 2 posições em um número de 3 dígitos rotaciona os dígitos corretamente
    assert circular_shift(123, 2) == '231'


def test_c5_r1():
    # [R1/fronteira] Deslocamento de 0 posições mantém os dígitos originais
    assert circular_shift(123, 0) == '123'


def test_c6_r1():
    # [R1/fronteira] Deslocamento maior que o número de dígitos (shift > quantidade de dígitos) retorna os dígitos invertidos
    assert circular_shift(12, 3) == '21'


def test_c7_r1():
    # [R1/fronteira] Deslocamento muito maior que o número de dígitos retorna os dígitos invertidos
    assert circular_shift(123, 100) == '321'


def test_c8_r1():
    # [R1/fronteira] Número de um único dígito com deslocamento maior que 1 (shift > quantidade de dígitos) retorna os dígitos invertidos, que é o próprio dígito
    assert circular_shift(7, 2) == '7'


def test_c9_r1():
    # [R1/normal] Número de um único dígito com deslocamento 1 retorna o próprio dígito como string
    assert circular_shift(7, 1) == '7'
