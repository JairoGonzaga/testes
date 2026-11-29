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
    # [R1/normal] Exemplo da docstring: deslocamento de 2 dígitos em 12 (igual ao número de dígitos) gera '12' após inversão
    r = circular_shift(12, 2)
    assert type(r).__name__ == 'str'
    assert r == '12'


def test_c3_r1():
    # [R1/normal] Deslocamento de 1 dígito em número de 3 dígitos
    r = circular_shift(123, 1)
    assert type(r).__name__ == 'str'
    assert r == '312'


def test_c4_r1():
    # [R1/normal] Deslocamento de 2 dígitos em número de 3 dígitos
    r = circular_shift(123, 2)
    assert type(r).__name__ == 'str'
    assert r == '231'


def test_c5_r1():
    # [R1/normal] Deslocamento de 3 dígitos (igual ao número de dígitos) em número de 3 dígitos
    r = circular_shift(123, 3)
    assert type(r).__name__ == 'str'
    assert r == '123'


def test_c6_r1():
    # [R1/normal] Número de um único dígito com deslocamento 1
    r = circular_shift(7, 1)
    assert type(r).__name__ == 'str'
    assert r == '7'


def test_c7_r1():
    # [R1/normal] Número de 4 dígitos com deslocamento 1
    r = circular_shift(1234, 1)
    assert type(r).__name__ == 'str'
    assert r == '4123'


def test_c8_r1():
    # [R1/normal] Número de 4 dígitos com deslocamento 3
    r = circular_shift(1234, 3)
    assert type(r).__name__ == 'str'
    assert r == '2341'


def test_c9_r1():
    # [R1/normal] Número com dígitos repetidos e deslocamento 1
    r = circular_shift(1100, 1)
    assert type(r).__name__ == 'str'
    assert r == '0110'


def test_c10_r1():
    # [R1/normal] Zero como entrada com deslocamento 1
    r = circular_shift(0, 1)
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c11_r1():
    # [R1/fronteira] Deslocamento 0 (nenhuma rotação) em número de 2 dígitos
    r = circular_shift(12, 0)
    assert type(r).__name__ == 'str'
    assert r == '12'


def test_c12_r1():
    # [R1/fronteira] Deslocamento 0 em número de 3 dígitos
    r = circular_shift(456, 0)
    assert type(r).__name__ == 'str'
    assert r == '456'


def test_c14_r1():
    # [R1/fronteira] Deslocamento igual ao número de dígitos em número de 4 dígitos (limite inferior do caso 'shift > dígitos' )
    r = circular_shift(1234, 4)
    assert type(r).__name__ == 'str'
    assert r == '1234'


def test_c15_r1():
    # [R1/fronteira] Deslocamento exatamente uma unidade acima do número de dígitos em número de 2 dígitos (shift > dígitos: inverter)
    r = circular_shift(12, 3)
    assert type(r).__name__ == 'str'
    assert r == '21'


def test_c16_r1():
    # [R1/fronteira] Deslocamento muito maior que o número de dígitos em número de 3 dígitos
    r = circular_shift(123, 10)
    assert type(r).__name__ == 'str'
    assert r == '321'


def test_c17_r1():
    # [R1/fronteira] Número de um dígito com deslocamento igual ao número de dígitos (1)
    r = circular_shift(5, 1)
    assert type(r).__name__ == 'str'
    assert r == '5'


def test_c18_r1():
    # [R1/fronteira] Número de um dígito com deslocamento maior que 1 (shift > dígitos: inverter, resultado igual ao original)
    r = circular_shift(5, 2)
    assert type(r).__name__ == 'str'
    assert r == '5'


def test_c19_r1():
    # [R1/normal] Argumentos passados como kwargs com deslocamento 1
    r = circular_shift(x=12, shift=1)
    assert type(r).__name__ == 'str'
    assert r == '21'


def test_c20_r1():
    # [R1/invalida] Deslocamento negativo: as regras não definem o resultado, portanto o caso só verifica entrada fora do domínio
    r = circular_shift(12, -1)
    assert type(r).__name__ == 'str'
    assert r == '21'


def test_c21_r1():
    # [R1/invalida] Entrada x não inteira (float): fora do domínio da assinatura 'inteiro x'
    r = circular_shift(12.5, 1)
    assert type(r).__name__ == 'str'
    assert r == '512.'


def test_c22_r1():
    # [R1/invalida] Entrada x negativa: a docstring fala em dígitos de um inteiro, não define tratamento de sinal
    r = circular_shift(-12, 1)
    assert type(r).__name__ == 'str'
    assert r == '2-1'
