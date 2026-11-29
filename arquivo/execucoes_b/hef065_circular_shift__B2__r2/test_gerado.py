"""Testes gerados pela condição B2 (agente v2) para hef065_circular_shift."""

import math

import pytest

from alvo import circular_shift


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: deslocamento de 1 em 12 inverte os dígitos para "21"
    assert circular_shift(12, 1) == '21'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: deslocamento igual ao número de dígitos (2) em 12 devolve "12"
    assert circular_shift(12, 2) == '12'


def test_c3_r1():
    # [R1/normal] Deslocamento 0 mantém os dígitos na ordem original
    assert circular_shift(12, 0) == '12'


def test_c4_r1():
    # [R1/normal] Deslocamento à direita de 1 em número de três dígitos move o último dígito para a frente
    assert circular_shift(123, 1) == '312'


def test_c5_r1():
    # [R1/normal] Deslocamento de 2 em número de três dígitos
    assert circular_shift(123, 2) == '231'


def test_c6_r1():
    # [R1/normal] Deslocamento de 3 (igual ao número de dígitos) em 123 mantém a ordem
    assert circular_shift(123, 3) == '123'


def test_c7_r1():
    # [R1/normal] Deslocamento de 1 em número de quatro dígitos
    assert circular_shift(1234, 1) == '4123'


def test_c8_r1():
    # [R1/normal] Deslocamento de 3 em número de quatro dígitos
    assert circular_shift(1234, 3) == '2341'


def test_c9_r1():
    # [R1/normal] Número de um único dígito com deslocamento 1 permanece igual
    assert circular_shift(7, 1) == '7'


def test_c10_r1():
    # [R1/normal] Dígitos repetidos são preservados no deslocamento
    assert circular_shift(1111, 1) == '1111'


def test_c11_r1():
    # [R1/normal] Zeros internos são deslocados como dígitos comuns
    assert circular_shift(1020, 1) == '0102'


def test_c12_r1():
    # [R1/fronteira] Deslocamento igual ao número de dígitos (2) em número de dois dígitos
    assert circular_shift(45, 2) == '45'


def test_c13_r1():
    # [R1/fronteira] Deslocamento uma unidade abaixo do número de dígitos (3 dígitos, shift 2)
    assert circular_shift(456, 2) == '564'


def test_c14_r1():
    # [R1/fronteira] Deslocamento uma unidade acima do número de dígitos (3 dígitos, shift 4) devolve dígitos invertidos
    assert circular_shift(456, 4) == '654'


def test_c15_r1():
    # [R1/fronteira] Deslocamento igual ao número de dígitos em número de um dígito (shift 1) mantém o valor
    assert circular_shift(9, 1) == '9'


def test_c16_r1():
    # [R1/fronteira] Deslocamento maior que o número de dígitos (shift 2, um dígito) devolve dígitos invertidos, que para um dígito é o próprio dígito
    assert circular_shift(9, 2) == '9'


def test_c17_r1():
    # [R1/fronteira] Deslocamento muito maior que o número de dígitos devolve os dígitos invertidos
    assert circular_shift(12345, 10) == '54321'


def test_c18_r1():
    # [R1/fronteira] Deslocamento de 5 (igual ao número de dígitos) em 12345 mantém a ordem
    assert circular_shift(12345, 5) == '12345'


def test_c19_r1():
    # [R1/fronteira] Deslocamento de 4 (uma unidade abaixo do número de dígitos) em 12345
    assert circular_shift(12345, 4) == '51234'


def test_c20_r1():
    # [R1/normal] Número grande com deslocamento 1 move o último dígito para a frente
    assert circular_shift(987654321, 1) == '198765432'
