"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef065_circular_shift."""

import math

import pytest

from alvo import circular_shift


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: deslocamento de 1 dígito em 12 gera '21'
    r = circular_shift(12, 1)
    assert type(r).__name__ == 'str'
    assert r == '21'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: deslocamento igual ao número de dígitos (2) em 12 gera '12'
    r = circular_shift(12, 2)
    assert type(r).__name__ == 'str'
    assert r == '12'


def test_c3_r1():
    # [R1/normal] Deslocamento de 1 em número de 3 dígitos, rotação à direita
    r = circular_shift(123, 1)
    assert type(r).__name__ == 'str'
    assert r == '312'


def test_c4_r1():
    # [R1/normal] Deslocamento de 2 em número de 3 dígitos
    r = circular_shift(123, 2)
    assert type(r).__name__ == 'str'
    assert r == '231'


def test_c5_r1():
    # [R1/normal] Deslocamento de 3 (igual ao número de dígitos) em 123 retorna o próprio número
    r = circular_shift(123, 3)
    assert type(r).__name__ == 'str'
    assert r == '123'


def test_c6_r1():
    # [R1/normal] Deslocamento de 1 em número de 4 dígitos
    r = circular_shift(1234, 1)
    assert type(r).__name__ == 'str'
    assert r == '4123'


def test_c7_r1():
    # [R1/normal] Deslocamento de 3 em número de 4 dígitos
    r = circular_shift(1234, 3)
    assert type(r).__name__ == 'str'
    assert r == '2341'


def test_c8_r1():
    # [R1/normal] Número de um único dígito com deslocamento 1 (igual ao número de dígitos)
    r = circular_shift(7, 1)
    assert type(r).__name__ == 'str'
    assert r == '7'


def test_c9_r1():
    # [R1/normal] Número com zeros internos, deslocamento 1
    r = circular_shift(100, 1)
    assert type(r).__name__ == 'str'
    assert r == '010'


def test_c10_r1():
    # [R1/normal] Zero como entrada com deslocamento 1
    r = circular_shift(0, 1)
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c11_r1():
    # [R1/fronteira] Deslocamento 0 mantém os dígitos na mesma ordem
    r = circular_shift(123, 0)
    assert type(r).__name__ == 'str'
    assert r == '123'


def test_c12_r1():
    # [R1/fronteira] Deslocamento de 3 em número de 3 dígitos equivale a deslocamento 0 (limite inferior do módulo)
    r = circular_shift(456, 3)
    assert type(r).__name__ == 'str'
    assert r == '456'


def test_c13_r1():
    # [R1/fronteira] Deslocamento igual ao número de dígitos menos um (3 - 1 = 2) em 456
    r = circular_shift(456, 2)
    assert type(r).__name__ == 'str'
    assert r == '564'


def test_c14_r1():
    # [R1/fronteira] Deslocamento exatamente igual ao número de dígitos (2) em número de 2 dígitos, lado de cima do limite
    r = circular_shift(45, 2)
    assert type(r).__name__ == 'str'
    assert r == '45'


def test_c15_r1():
    # [R1/fronteira] Deslocamento um acima do número de dígitos (3 > 2): retorna dígitos invertidos
    r = circular_shift(12, 3)
    assert type(r).__name__ == 'str'
    assert r == '21'


def test_c17_r1():
    # [R1/normal] Deslocamento bem maior que o número de dígitos: retorna dígitos invertidos
    r = circular_shift(123, 5)
    assert type(r).__name__ == 'str'
    assert r == '321'


def test_c18_r1():
    # [R1/normal] Deslocamento grande em número de 4 dígitos, acima do número de dígitos: inversão
    r = circular_shift(1234, 9)
    assert type(r).__name__ == 'str'
    assert r == '4321'


def test_c19_r1():
    # [R1/normal] Número de 3 dígitos com deslocamento acima do número de dígitos produz inversão de 123
    r = circular_shift(123, 4)
    assert type(r).__name__ == 'str'
    assert r == '321'


def test_c20_r1():
    # [R1/normal] Número de um dígito com deslocamento acima do número de dígitos (2 > 1): inversão de um dígito
    r = circular_shift(5, 2)
    assert type(r).__name__ == 'str'
    assert r == '5'


def test_c21_r1():
    # [R1/normal] Número de 5 dígitos com deslocamento 2
    r = circular_shift(12345, 2)
    assert type(r).__name__ == 'str'
    assert r == '45123'


def test_c22_r1():
    # [R1/normal] Número de 5 dígitos com deslocamento 4
    r = circular_shift(12345, 4)
    assert type(r).__name__ == 'str'
    assert r == '23451'


def test_c23_r1():
    # [R1/normal] Número grande de 6 dígitos com deslocamento 1
    r = circular_shift(987654, 1)
    assert type(r).__name__ == 'str'
    assert r == '498765'
