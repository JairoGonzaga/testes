"""Testes gerados pela condição B2 (agente v2) para hef065_circular_shift."""

import math

import pytest

from alvo import circular_shift


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: deslocamento de 1 em 12 retorna '21'
    assert circular_shift(12, 1) == '21'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: deslocamento igual ao número de dígitos (2) em 12 retorna '12'
    assert circular_shift(12, 2) == '12'


def test_c3_r1():
    # [R1/normal] Deslocamento de 1 em número de 3 dígitos rotaciona à direita
    assert circular_shift(123, 1) == '312'


def test_c4_r1():
    # [R1/normal] Deslocamento de 2 em número de 3 dígitos
    assert circular_shift(123, 2) == '231'


def test_c5_r1():
    # [R1/normal] Deslocamento de 3 (igual ao número de dígitos) em 123 retorna o original
    assert circular_shift(123, 3) == '123'


def test_c6_r1():
    # [R1/normal] Número de 4 dígitos com deslocamento 1
    assert circular_shift(1234, 1) == '4123'


def test_c7_r1():
    # [R1/normal] Número de 4 dígitos com deslocamento 3
    assert circular_shift(1234, 3) == '2341'


def test_c8_r1():
    # [R1/normal] Número de 5 dígitos com deslocamento 2
    assert circular_shift(12345, 2) == '45123'


def test_c9_r1():
    # [R1/normal] Dígitos repetidos com deslocamento 1
    assert circular_shift(1111, 1) == '1111'


def test_c10_r1():
    # [R1/normal] Zeros internos preservados no deslocamento
    assert circular_shift(1002, 1) == '2100'


def test_c11_r1():
    # [R1/fronteira] Deslocamento zero mantém o número original
    assert circular_shift(12, 0) == '12'


def test_c12_r1():
    # [R1/fronteira] Deslocamento igual a 0 com número de um dígito
    assert circular_shift(7, 0) == '7'


def test_c13_r1():
    # [R1/fronteira] Número de um dígito com deslocamento igual ao número de dígitos (1)
    assert circular_shift(7, 1) == '7'


def test_c14_r1():
    # [R1/fronteira] Deslocamento um acima do número de dígitos (2 dígitos, shift 3) retorna dígitos invertidos
    assert circular_shift(12, 3) == '21'


def test_c15_r1():
    # [R1/fronteira] Deslocamento muito maior que o número de dígitos retorna dígitos invertidos
    assert circular_shift(123, 10) == '321'


def test_c16_r1():
    # [R1/fronteira] Número de um dígito com deslocamento maior que 1 retorna dígito invertido (igual ao próprio)
    assert circular_shift(5, 4) == '5'


def test_c17_r1():
    # [R1/fronteira] Número de 3 dígitos com deslocamento 4 (uma unidade acima do número de dígitos) retorna invertido
    assert circular_shift(123, 4) == '321'


def test_c18_r1():
    # [R1/fronteira] Número de 3 dígitos com deslocamento 2 (uma unidade abaixo do número de dígitos) rotaciona
    assert circular_shift(123, 2) == '231'


def test_c19_r1():
    # [R1/normal] Número de 6 dígitos com deslocamento 1
    assert circular_shift(123456, 1) == '612345'


def test_c20_r1():
    # [R1/normal] Número de 6 dígitos com deslocamento 5
    assert circular_shift(123456, 5) == '234561'


def test_c21_r1():
    # [R1/normal] Número de 6 dígitos com deslocamento maior que o número de dígitos retorna invertido
    assert circular_shift(123456, 7) == '654321'


def test_c22_r1():
    # [R1/normal] Número de 2 dígitos com deslocamento 0 retorna o original
    assert circular_shift(98, 0) == '98'
