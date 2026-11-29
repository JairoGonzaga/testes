"""Testes gerados pela condição B (agente) para hef065_circular_shift."""

import math

import pytest

from alvo import circular_shift


def test_c1_r1():
    # [R1/normal] Deslocamento de 1 posição em um número de 2 dígitos inverte os dígitos (exemplo da docstring)
    assert circular_shift(12, 1) == '21'


def test_c2_r1():
    # [R1/normal] Deslocamento igual ao número de dígitos devolve os dígitos na ordem original (exemplo da docstring)
    assert circular_shift(12, 2) == '12'


def test_c3_r1():
    # [R1/normal] Deslocamento de 1 posição em número de 3 dígitos move o último dígito para o início
    assert circular_shift(123, 1) == '312'


def test_c4_r1():
    # [R1/normal] Deslocamento de 2 posições em número de 3 dígitos, rotação circular à direita
    assert circular_shift(123, 2) == '231'


def test_c5_r1():
    # [R1/fronteira] Deslocamento igual ao número de dígitos em número de 3 dígitos devolve a sequência original
    assert circular_shift(123, 3) == '123'


def test_c6_r1():
    # [R1/fronteira] Número de um único dígito com deslocamento 1 devolve o próprio dígito
    assert circular_shift(7, 1) == '7'


def test_c7_r1():
    # [R1/fronteira] Deslocamento maior que o número de dígitos devolve os dígitos invertidos (regra explícita do enunciado)
    assert circular_shift(12, 3) == '21'


def test_c8_r1():
    # [R1/fronteira] Deslocamento muito maior que o número de dígitos devolve os dígitos invertidos
    assert circular_shift(123, 10) == '321'


def test_c9_r1():
    # [R1/fronteira] Deslocamento de 1 posição em número de 4 dígitos
    assert circular_shift(1234, 1) == '4123'
