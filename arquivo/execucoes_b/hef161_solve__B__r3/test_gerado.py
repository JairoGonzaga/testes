"""Testes gerados pela condição B (agente) para hef161_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] String somente com dígitos não possui letras, portanto deve ser invertida
    assert solve('1234') == '4321'


def test_c2_r1():
    # [R1/normal] Todas as letras minúsculas devem virar maiúsculas
    assert solve('ab') == 'AB'


def test_c3_r1():
    # [R1/normal] Caracteres não alfabéticos são mantidos e apenas as letras trocam de caixa
    assert solve('#a@C') == '#A@c'


def test_c4_r1():
    # [R1/normal] Letras maiúsculas devem virar minúsculas
    assert solve('AB') == 'ab'


def test_c5_r1():
    # [R1/normal] Mistura de caixa em palavra com letras, sem caracteres especiais
    assert solve('aBcD') == 'AbCd'


def test_c6_r1():
    # [R1/normal] Caracteres não alfabéticos permanecem nas mesmas posições, letras trocam de caixa
    assert solve('a1B2c3') == 'A1b2C3'


def test_c7_r1():
    # [R1/fronteira] String com um único caractere alfabético minúsculo
    assert solve('a') == 'A'


def test_c8_r1():
    # [R1/fronteira] String com um único caractere alfabético maiúsculo
    assert solve('Z') == 'z'


def test_c9_r1():
    # [R1/fronteira] String com um único dígito, sem letras, deve ser invertida (permanece igual)
    assert solve('7') == '7'


def test_c10_r1():
    # [R1/fronteira] String vazia não contém letras e, invertida, continua vazia
    assert solve('') == ''


def test_c11_r1():
    # [R1/normal] String somente com símbolos não possui letras, deve ser invertida
    assert solve('#@!') == '!@#'


def test_c12_r1():
    # [R1/normal] Espaços são caracteres não alfabéticos e são mantidos; sem letras, a string é invertida
    assert solve('1 2 3') == '3 2 1'


def test_c13_r1():
    # [R1/normal] Espaços são mantidos enquanto as letras trocam de caixa
    assert solve('a b') == 'A B'


def test_c14_r1():
    # [R1/normal] Caracteres acentuados são letras e devem trocar de caixa
    assert solve('é') == 'É'
