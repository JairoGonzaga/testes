"""Testes gerados pela condição B (agente) para hef161_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] String apenas com dígitos não possui letras, portanto deve ser invertida
    assert solve('1234') == '4321'


def test_c2_r1():
    # [R1/normal] Todas as letras minúsculas devem ser convertidas para maiúsculas
    assert solve('ab') == 'AB'


def test_c3_r1():
    # [R1/normal] Letras têm o caso invertido e caracteres não alfabéticos são mantidos, mesmo com letras de casos mistos
    assert solve('#a@C') == '#A@c'


def test_c4_r1():
    # [R1/fronteira] String vazia não contém letras, portanto a inversão de uma string vazia resulta em string vazia
    assert solve('') == ''


def test_c5_r1():
    # [R1/fronteira] Única letra minúscula deve ter o caso invertido
    assert solve('a') == 'A'


def test_c6_r1():
    # [R1/fronteira] Única letra maiúscula deve ter o caso invertido
    assert solve('Z') == 'z'


def test_c7_r1():
    # [R1/normal] String somente com símbolos não possui letras, deve ser invertida e os símbolos mantidos
    assert solve('#@!') == '!@#'


def test_c8_r1():
    # [R1/normal] Espaços são mantidos na posição original quando há letras, apenas o caso das letras é invertido
    assert solve('a b') == 'A B'


def test_c9_r1():
    # [R1/normal] String com letras acentuadas e mistas deve ter o caso invertido nas letras
    assert solve('aBc1') == 'AbC1'
