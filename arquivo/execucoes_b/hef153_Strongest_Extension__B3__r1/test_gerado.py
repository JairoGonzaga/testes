"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef153_Strongest_Extension."""

import math

import pytest

from alvo import Strongest_Extension


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com extensões variadas; a mais forte deve ser retornada
    r = Strongest_Extension('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed'])
    assert type(r).__name__ == 'str'
    assert r == 'Slices.SErviNGSliCes'


def test_c2_r1():
    # [R1/normal] Exemplo do enunciado com ['AA', 'Be', 'CC']; 'AA' tem força 2 e deve vencer
    r = Strongest_Extension('my_class', ['AA', 'Be', 'CC'])
    assert type(r).__name__ == 'str'
    assert r == 'my_class.AA'


def test_c3_r1():
    # [R1/normal] Extensão única na lista deve ser escolhida
    r = Strongest_Extension('Foo', ['Bar'])
    assert type(r).__name__ == 'str'
    assert r == 'Foo.Bar'


def test_c4_r1():
    # [R1/normal] Extensão apenas com maiúsculas tem força máxima entre as demais
    r = Strongest_Extension('Cls', ['abc', 'XYZ', 'AbC'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.XYZ'


def test_c5_r1():
    # [R1/normal] Extensão apenas com minúsculas tem força mínima; deve perder para outra com menos minúsculas
    r = Strongest_Extension('Cls', ['abcd', 'Ab'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.Ab'


def test_c6_r1():
    # [R1/normal] Força negativa é tratada corretamente; a de menor minúsculas vence
    r = Strongest_Extension('Cls', ['aaaA', 'aBBBB'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.aBBBB'


def test_c7_r1():
    # [R1/normal] Extensão mais forte no meio da lista
    r = Strongest_Extension('Cls', ['abc', 'ABCD', 'xy'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.ABCD'


def test_c8_r1():
    # [R1/normal] Extensão mais forte no fim da lista
    r = Strongest_Extension('Cls', ['ab', 'cd', 'EFG'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.EFG'


def test_c9_r1():
    # [R1/normal] Extensões com caracteres não alfabéticos: apenas letras contam
    r = Strongest_Extension('Cls', ['A1B2', 'C3d'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.A1B2'


def test_c10_r1():
    # [R1/normal] Nome da classe com underscore e letras maiúsculas é preservado na saída
    r = Strongest_Extension('My_Class', ['Ok', 'no'])
    assert type(r).__name__ == 'str'
    assert r == 'My_Class.Ok'


def test_c11_r1():
    # [R1/fronteira] Empate de força entre duas extensões: deve vencer a primeira da lista
    r = Strongest_Extension('Cls', ['AB', 'CD'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.AB'


def test_c12_r1():
    # [R1/fronteira] Empate com força zero: 'Ab' e 'aB' têm CAP-SM = 0, deve vencer a primeira
    r = Strongest_Extension('Cls', ['aB', 'Ab'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.aB'


def test_c13_r1():
    # [R1/fronteira] Empate entre três extensões com mesma força; vence a primeira
    r = Strongest_Extension('Cls', ['Xy', 'Ab', 'Zw'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.Xy'


def test_c14_r1():
    # [R1/fronteira] Empate no topo com uma terceira mais fraca; vence a primeira entre as mais fortes
    r = Strongest_Extension('Cls', ['QQ', 'ab', 'RR'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.QQ'


def test_c15_r1():
    # [R1/fronteira] Extensão de uma única letra maiúscula contra uma de uma letra minúscula
    r = Strongest_Extension('Cls', ['a', 'B'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.B'


def test_c16_r1():
    # [R1/fronteira] Extensão de uma letra minúscula e uma sem letras: força zero versus força zero, vence a primeira
    r = Strongest_Extension('Cls', ['a', '1'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.1'


def test_c17_r1():
    # [R1/fronteira] Extensão sem nenhuma letra tem força zero e deve ser a escolhida frente a força negativa
    r = Strongest_Extension('Cls', ['abc', '12'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.12'


def test_c18_r1():
    # [R1/fronteira] Nome de classe vazio: a saída deve seguir o formato ClassName.Extension
    r = Strongest_Extension('', ['AB'])
    assert type(r).__name__ == 'str'
    assert r == '.AB'


def test_c19_r1():
    # [R1/fronteira] Extensão com uma maiúscula a mais que uma com uma minúscula a mais, em lista com várias
    r = Strongest_Extension('Cls', ['aBc', 'AbC', 'Abcd'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.AbC'
