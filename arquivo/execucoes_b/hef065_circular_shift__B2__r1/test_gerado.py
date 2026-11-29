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
    # [R1/normal] Deslocamento de 0 mantém os dígitos na mesma ordem
    assert circular_shift(12, 0) == '12'


def test_c4_r1():
    # [R1/normal] Deslocamento de 1 em número de três dígitos move o último dígito para a frente
    assert circular_shift(123, 1) == '312'


def test_c5_r1():
    # [R1/normal] Deslocamento de 2 em número de três dígitos
    assert circular_shift(123, 2) == '231'


def test_c6_r1():
    # [R1/normal] Deslocamento de 3 (igual ao número de dígitos) em 123 retorna os dígitos originais
    assert circular_shift(123, 3) == '123'


def test_c7_r1():
    # [R1/normal] Deslocamento de 1 em número de quatro dígitos
    assert circular_shift(1234, 1) == '4123'


def test_c8_r1():
    # [R1/normal] Deslocamento de 3 em número de quatro dígitos
    assert circular_shift(1234, 3) == '2341'


def test_c9_r1():
    # [R1/normal] Número de um único dígito com deslocamento 0 retorna o próprio dígito
    assert circular_shift(7, 0) == '7'


def test_c10_r1():
    # [R1/normal] Número de um único dígito com deslocamento igual ao número de dígitos (1)
    assert circular_shift(7, 1) == '7'


def test_c11_r1():
    # [R1/normal] Deslocamento de 1 em número com dígitos repetidos
    assert circular_shift(1111, 1) == '1111'


def test_c12_r1():
    # [R1/normal] Número com zero interno preservado no deslocamento
    assert circular_shift(105, 1) == '510'


def test_c13_r1():
    # [R1/normal] Número com zero final: deslocamento de 1 traz o zero para a frente
    assert circular_shift(120, 1) == '012'


def test_c14_r1():
    # [R1/fronteira] Deslocamento igual ao número de dígitos (1) para número de um dígito, limite inferior do caso de inversão
    assert circular_shift(5, 1) == '5'


def test_c15_r1():
    # [R1/fronteira] Deslocamento um acima do número de dígitos (3) em 123: dígitos invertidos
    assert circular_shift(123, 4) == '321'


def test_c16_r1():
    # [R1/fronteira] Deslocamento igual ao número de dígitos menos um (2) em número de três dígitos
    assert circular_shift(123, 2) == '231'


def test_c17_r1():
    # [R1/fronteira] Deslocamento muito maior que o número de dígitos: dígitos invertidos
    assert circular_shift(12, 100) == '21'


def test_c18_r1():
    # [R1/fronteira] Deslocamento de 2 em número de dois dígitos, limite: volta ao original
    assert circular_shift(98, 2) == '98'


def test_c19_r1():
    # [R1/normal] Número grande com deslocamento de 1
    assert circular_shift(123456789, 1) == '912345678'


def test_c20_r1():
    # [R1/normal] Número grande com deslocamento maior que o número de dígitos (9): dígitos invertidos
    assert circular_shift(123456789, 12) == '987654321'


def test_c21_r1():
    # [R1/normal] Número de dois dígitos com deslocamento 1 invertendo os dígitos
    assert circular_shift(45, 1) == '54'


def test_c22_r1():
    # [R1/invalida] Shift negativo não é definido pelas regras
    with pytest.raises(ValueError):
        circular_shift(12, -1)
