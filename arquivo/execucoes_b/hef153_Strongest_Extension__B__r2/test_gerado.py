"""Testes gerados pela condição B (agente) para hef153_Strongest_Extension."""

import math

import pytest

from alvo import Strongest_Extension


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'SErviNGSliCes' tem força -1 e é a mais forte entre as extensões dadas
    assert Strongest_Extension('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed']) == 'Slices.SErviNGSliCes'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com lista de três extensões: 'AA' (força 2) é a mais forte frente a 'Be' (força -1) e 'CC' (força 2), empate resolvido pela primeira ocorrência
    assert Strongest_Extension('my_class', ['AA', 'Be', 'CC']) == 'my_class.AA'


def test_c3_r1():
    # [R1/normal] Extensão com mais maiúsculas que minúsculas vence extensões com menos diferença
    assert Strongest_Extension('Foo', ['abc', 'ABcd', 'A']) == 'Foo.A'


def test_c4_r1():
    # [R1/normal] Força é CAP - SM: extensão só com maiúsculas tem força positiva e vence extensão com minúsculas
    assert Strongest_Extension('Bar', ['xyz', 'QWE']) == 'Bar.QWE'


def test_c5_r1():
    # [R1/normal] Extensão só com minúsculas tem força negativa e é escolhida se for a única
    assert Strongest_Extension('Baz', ['abc']) == 'Baz.abc'


def test_c6_r1():
    # [R1/fronteira] Empate de força entre duas extensões: deve ser escolhida a que aparece primeiro na lista
    assert Strongest_Extension('K', ['Ab', 'Cd']) == 'K.Ab'


def test_c7_r1():
    # [R1/fronteira] Empate de força com ordem invertida: a primeira da lista (Cd) deve ser escolhida
    assert Strongest_Extension('K', ['Cd', 'Ab']) == 'K.Cd'


def test_c8_r1():
    # [R1/fronteira] Extensão de um único caractere maiúsculo, sem outras opções
    assert Strongest_Extension('Solo', ['A']) == 'Solo.A'


def test_c9_r1():
    # [R1/fronteira] Lista com uma única extensão composta somente de minúsculas (força negativa) ainda é retornada
    assert Strongest_Extension('Solo', ['abcdef']) == 'Solo.abcdef'


def test_c10_r1():
    # [R1/fronteira] Extensões de mesma força com maiúsculas e minúsculas diferentes: 'Ab' (0) e 'AAbb' (0) empatam, vence a primeira
    assert Strongest_Extension('M', ['AAbb', 'Ab']) == 'M.AAbb'


def test_c11_r1():
    # [R1/fronteira] Extensão contendo caracteres não alfabéticos: apenas letras maiúsculas e minúsculas contam para a força
    assert Strongest_Extension('N', ['A1_2', 'B']) == 'N.A1_2'


def test_c12_r1():
    # [R1/fronteira] Lista de extensões vazia: não há extensão a escolher
    with pytest.raises(ValueError):
        Strongest_Extension('Empty', [])
