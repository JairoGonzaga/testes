"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef065_circular_shift."""

import math

import pytest

from alvo import circular_shift


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: deslocamento de 1 dígito em 12 inverte para '21'
    r = circular_shift(12, 1)
    assert type(r).__name__ == 'str'
    assert r == '21'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: deslocamento igual ao número de dígitos (2) em 12 retorna '12'
    r = circular_shift(12, 2)
    assert type(r).__name__ == 'str'
    assert r == '12'


def test_c3_r1():
    # [R1/normal] Número de um único dígito com deslocamento 1 (shift igual ao número de dígitos)
    r = circular_shift(7, 1)
    assert type(r).__name__ == 'str'
    assert r == '7'


def test_c4_r1():
    # [R1/normal] Número de três dígitos com deslocamento 1 rotaciona o último dígito para a frente
    r = circular_shift(123, 1)
    assert type(r).__name__ == 'str'
    assert r == '312'


def test_c5_r1():
    # [R1/normal] Número de três dígitos com deslocamento 2
    r = circular_shift(123, 2)
    assert type(r).__name__ == 'str'
    assert r == '231'


def test_c6_r1():
    # [R1/normal] Número de três dígitos com deslocamento 3 (igual ao número de dígitos) retorna original
    r = circular_shift(123, 3)
    assert type(r).__name__ == 'str'
    assert r == '123'


def test_c7_r1():
    # [R1/normal] Deslocamento 0 deve retornar os dígitos sem alteração
    r = circular_shift(123, 0)
    assert type(r).__name__ == 'str'
    assert r == '123'


def test_c8_r1():
    # [R1/normal] Número com zero interno e deslocamento 1
    r = circular_shift(105, 1)
    assert type(r).__name__ == 'str'
    assert r == '510'


def test_c9_r1():
    # [R1/normal] Número com dígitos repetidos e deslocamento 1
    r = circular_shift(1111, 1)
    assert type(r).__name__ == 'str'
    assert r == '1111'


def test_c10_r1():
    # [R1/normal] Número de quatro dígitos com deslocamento 1
    r = circular_shift(1234, 1)
    assert type(r).__name__ == 'str'
    assert r == '4123'


def test_c11_r1():
    # [R1/normal] Número de quatro dígitos com deslocamento 3
    r = circular_shift(1234, 3)
    assert type(r).__name__ == 'str'
    assert r == '2341'


def test_c12_r1():
    # [R1/fronteira] Deslocamento igual ao número de dígitos (4) em número de quatro dígitos
    r = circular_shift(1234, 4)
    assert type(r).__name__ == 'str'
    assert r == '1234'


def test_c13_r1():
    # [R1/fronteira] Deslocamento um acima do número de dígitos (5 > 4): dígitos devem ser invertidos
    r = circular_shift(1234, 5)
    assert type(r).__name__ == 'str'
    assert r == '4321'


def test_c15_r1():
    # [R1/fronteira] Deslocamento muito maior que o número de dígitos: dígitos invertidos
    r = circular_shift(12, 10)
    assert type(r).__name__ == 'str'
    assert r == '21'


def test_c16_r1():
    # [R1/fronteira] Número de dígito único com deslocamento 0 (limite inferior do shift)
    r = circular_shift(5, 0)
    assert type(r).__name__ == 'str'
    assert r == '5'


def test_c17_r1():
    # [R1/fronteira] Número de dígito único com deslocamento maior que 1: dígitos invertidos (trivialmente iguais)
    r = circular_shift(5, 2)
    assert type(r).__name__ == 'str'
    assert r == '5'


def test_c18_r1():
    # [R1/fronteira] Número zero com deslocamento 1
    r = circular_shift(0, 1)
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c19_r1():
    # [R1/normal] Número de cinco dígitos com deslocamento 2
    r = circular_shift(12345, 2)
    assert type(r).__name__ == 'str'
    assert r == '45123'


def test_c20_r1():
    # [R1/normal] Número de dois dígitos com deslocamento 0 mantém a ordem
    r = circular_shift(98, 0)
    assert type(r).__name__ == 'str'
    assert r == '98'


def test_c21_r1():
    # [R1/invalida] Deslocamento negativo: regras não definem o comportamento; entrada fora do domínio
    r = circular_shift(123, -1)
    assert type(r).__name__ == 'str'
    assert r == '231'


def test_c22_r1():
    # [R1/invalida] Entrada x não inteira (string): regras pedem um inteiro, comportamento não definido
    r = circular_shift('12', 1)
    assert type(r).__name__ == 'str'
    assert r == '21'
