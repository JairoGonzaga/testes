"""Testes gerados pela condição B (agente) para hef044_change_base."""

import math

import pytest

from alvo import change_base


def test_c1_r1():
    # [R1/normal] Conversão do exemplo da docstring: 8 na base 3 resulta em '22'
    assert change_base(8, 3) == '22'


def test_c2_r1():
    # [R1/normal] Conversão do exemplo da docstring: 8 na base 2 resulta em '1000'
    assert change_base(8, 2) == '1000'


def test_c3_r1():
    # [R1/normal] Conversão do exemplo da docstring: 7 na base 2 resulta em '111'
    assert change_base(7, 2) == '111'


def test_c4_r1():
    # [R1/fronteira] Zero convertido para qualquer base menor que 10 resulta na representação '0'
    assert change_base(0, 2) == '0'


def test_c5_r1():
    # [R1/fronteira] Número igual à base é representado como '10' (primeiro número com dois dígitos)
    assert change_base(5, 5) == '10'


def test_c6_r1():
    # [R1/fronteira] Número menor que a base é representado por um único dígito igual ao próprio número
    assert change_base(2, 3) == '2'


def test_c7_r1():
    # [R1/fronteira] Base 9 é o maior valor de base permitido pela especificação (bases menores que 10); 8 na base 9 resulta em '8'
    assert change_base(8, 9) == '8'


def test_c8_r1():
    # [R1/normal] Número 9 na base 9 resulta em '10', mostrando o transbordo para o segundo dígito na maior base permitida
    assert change_base(9, 9) == '10'


def test_c9_r1():
    # [R1/normal] Conversão de número maior que a base com múltiplos dígitos: 100 na base 3 resulta em '10201'
    assert change_base(100, 3) == '10201'


def test_c10_r1():
    # [R1/normal] Base 2 com número grande: 255 resulta em '11111111'
    assert change_base(255, 2) == '11111111'


def test_c11_r1():
    # [R1/normal] Retorno é do tipo string (representação em string), conforme a especificação
    assert change_base(8, 3) == '22'
