"""Testes gerados pela condição B (agente) para hef153_Strongest_Extension."""

import math

import pytest

from alvo import Strongest_Extension


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: escolhe a extensão de maior força (CAP - SM) entre ['SErviNGSliCes', 'Cheese', 'StuFfed'], força -1 para 'SErviNGSliCes'
    assert Strongest_Extension('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed']) == 'Slices.SErviNGSliCes'


def test_c2_r1():
    # [R1/normal] Exemplo do enunciado: ['AA', 'Be', 'CC'] com AA e CC de força 2 empatadas; deve vencer a primeira (AA)
    assert Strongest_Extension('my_class', ['AA', 'Be', 'CC']) == 'my_class.AA'


def test_c3_r1():
    # [R1/normal] Extensão única na lista retorna ela mesma
    assert Strongest_Extension('Foo', ['Bar']) == 'Foo.Bar'


def test_c4_r1():
    # [R1/fronteira] Empate de força entre extensões: a primeira da lista deve ser escolhida (ordem de desempate)
    assert Strongest_Extension('K', ['ab', 'cd', 'EF']) == 'K.ab'


def test_c5_r1():
    # [R1/fronteira] Empate na ordem inversa: a extensão que vem primeiro na lista vence mesmo se for a de menor posição lexicográfica
    assert Strongest_Extension('K', ['zz', 'AA']) == 'K.zz'


def test_c6_r1():
    # [R1/fronteira] Força zero (CAP == SM) com outra de força maior: a de força maior vence
    assert Strongest_Extension('K', ['aA', 'BC']) == 'K.BC'


def test_c7_r1():
    # [R1/normal] Extensão composta apenas por maiúsculas tem a maior força possível frente a minúsculas
    assert Strongest_Extension('K', ['abcdef', 'ABC', 'xyz']) == 'K.ABC'


def test_c8_r1():
    # [R1/normal] Extensão apenas com minúsculas tem força negativa; é escolhida só se for a única ou a de maior força entre negativas
    assert Strongest_Extension('K', ['abc', 'ab']) == 'K.ab'


def test_c9_r1():
    # [R1/fronteira] Caracteres que não são letras (dígitos, underscore) não contam para CAP nem SM
    assert Strongest_Extension('K', ['A_1', 'B2C']) == 'K.B2C'


def test_c10_r1():
    # [R1/fronteira] Extensão de uma única letra maiúscula com força 1 vence extensão de força 0
    assert Strongest_Extension('K', ['aa', 'A']) == 'K.A'
