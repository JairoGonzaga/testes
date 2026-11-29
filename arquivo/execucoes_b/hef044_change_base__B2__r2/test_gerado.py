"""Testes gerados pela condição B2 (agente v2) para hef044_change_base."""

import math

import pytest

from alvo import change_base


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 na base 3 resulta em '22'
    assert change_base(8, 3) == '22'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 8 na base 2 resulta em '1000'
    assert change_base(8, 2) == '1000'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 7 na base 2 resulta em '111'
    assert change_base(7, 2) == '111'


def test_c4_r1():
    # [R1/normal] Zero convertido para qualquer base resulta em '0'
    assert change_base(0, 2) == '0'


def test_c5_r1():
    # [R1/normal] Número menor que a base permanece com um único dígito igual a ele mesmo
    assert change_base(2, 5) == '2'


def test_c6_r1():
    # [R1/normal] Valor igual à base converte para '10'
    assert change_base(5, 5) == '10'


def test_c7_r1():
    # [R1/normal] Base 2 com número maior: 10 vira '1010'
    assert change_base(10, 2) == '1010'


def test_c8_r1():
    # [R1/normal] Base 3 com 10 resulta em '101'
    assert change_base(10, 3) == '101'


def test_c9_r1():
    # [R1/normal] Base 4 com 15 resulta em '33'
    assert change_base(15, 4) == '33'


def test_c10_r1():
    # [R1/normal] Base 5 com 25 resulta em '100'
    assert change_base(25, 5) == '100'


def test_c11_r1():
    # [R1/normal] Base 6 com 35 resulta em '55'
    assert change_base(35, 6) == '55'


def test_c12_r1():
    # [R1/normal] Base 7 com 49 resulta em '100'
    assert change_base(49, 7) == '100'


def test_c13_r1():
    # [R1/normal] Base 8 com 64 resulta em '100'
    assert change_base(64, 8) == '100'


def test_c14_r1():
    # [R1/normal] Base 9 com 80 resulta em '88'
    assert change_base(80, 9) == '88'


def test_c15_r1():
    # [R1/normal] Base 2 com número grande 255 resulta em '11111111'
    assert change_base(255, 2) == '11111111'


def test_c16_r1():
    # [R1/normal] Base 3 com 1 resulta em '1'
    assert change_base(1, 3) == '1'


def test_c17_r1():
    # [R1/fronteira] Limite inferior de base permitida (2) com x=1
    assert change_base(1, 2) == '1'


def test_c18_r1():
    # [R1/fronteira] Limite superior de base permitida (9) com x=8 resulta em '8'
    assert change_base(8, 9) == '8'


def test_c19_r1():
    # [R1/fronteira] Limite superior de base (9) com x=9 resulta em '10'
    assert change_base(9, 9) == '10'


def test_c20_r1():
    # [R1/fronteira] Base 2 com x=2 resulta em '10'
    assert change_base(2, 2) == '10'


def test_c21_r1():
    # [R1/fronteira] Base 9 com x=0 resulta em '0'
    assert change_base(0, 9) == '0'


def test_c22_r1():
    # [R1/normal] Argumentos passados como keyword produzem o mesmo resultado
    assert change_base(x=8, base=2) == '1000'
