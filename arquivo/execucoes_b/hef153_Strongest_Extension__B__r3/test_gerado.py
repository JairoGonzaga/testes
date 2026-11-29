"""Testes gerados pela condição B (agente) para hef153_Strongest_Extension."""

import math

import pytest

from alvo import Strongest_Extension


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: escolhe a extensão de maior força entre ['SErviNGSliCes', 'Cheese', 'StuFfed'] (força -1 para a primeira)
    assert Strongest_Extension('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed']) == 'Slices.SErviNGSliCes'


def test_c2_r1():
    # [R1/normal] Exemplo do enunciado: ['AA', 'Be', 'CC'] - AA e CC têm força 2, Be tem força 0; vence AA por ser o primeiro empatado
    assert Strongest_Extension('my_class', ['AA', 'Be', 'CC']) == 'my_class.AA'


def test_c3_r1():
    # [R1/normal] Extensão única na lista deve ser retornada
    assert Strongest_Extension('Foo', ['Bar']) == 'Foo.Bar'


def test_c4_r1():
    # [R1/normal] Força calculada como CAP - SM: 'ABc' tem força 1 e 'Abcd' tem força -2; vence 'ABc'
    assert Strongest_Extension('K', ['Abcd', 'ABc']) == 'K.ABc'


def test_c5_r1():
    # [R1/normal] Empate de força entre extensões: deve vencer a primeira da lista (ambas com força 0, 'ab' e 'Ab'... usando 'aB' e 'Ba' com força 0)
    assert Strongest_Extension('Cls', ['aB', 'Ba']) == 'Cls.aB'


def test_c6_r1():
    # [R1/normal] Empate entre extensões de força máxima posicionadas no final: a primeira ocorrência prevalece sobre as seguintes com mesma força
    assert Strongest_Extension('Cls', ['ab', 'XY', 'ZW']) == 'Cls.XY'


def test_c7_r1():
    # [R1/fronteira] Extensão de força negativa máxima isolada ainda é retornada (sem valor padrão de exclusão)
    assert Strongest_Extension('Cls', ['abc', 'de']) == 'Cls.abc'


def test_c8_r1():
    # [R1/fronteira] Nome de classe vazio: a formatação ClassName.ExtensionName é mantida com prefixo vazio
    assert Strongest_Extension('', ['AA']) == '.AA'


def test_c9_r1():
    # [R1/fronteira] Extensão com caracteres não alfabéticos: somente maiúsculas e minúsculas contam; '1_2' tem força 0 e 'AB' tem força 2, vence 'AB'
    assert Strongest_Extension('Cls', ['1_2', 'AB']) == 'Cls.AB'
