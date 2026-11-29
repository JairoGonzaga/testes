"""Testes gerados pela condição B2 (agente v2) para hef153_Strongest_Extension."""

import math

import pytest

from alvo import Strongest_Extension


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'SErviNGSliCes' tem força -1 e é a mais forte entre as três extensões
    assert Strongest_Extension('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed']) == 'Slices.SErviNGSliCes'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com 'my_class': 'AA' (força 2) vence 'Be' (força -1) e 'CC' (força 2) empata, mas 'AA' vem primeiro
    assert Strongest_Extension('my_class', ['AA', 'Be', 'CC']) == 'my_class.AA'


def test_c3_r1():
    # [R1/normal] Extensão com mais maiúsculas que minúsculas vence as demais
    assert Strongest_Extension('Foo', ['abc', 'ABCd', 'Ab']) == 'Foo.ABCd'


def test_c4_r1():
    # [R1/normal] Extensão só com minúsculas tem força negativa e perde para extensão com maiúsculas
    assert Strongest_Extension('Foo', ['abc', 'A']) == 'Foo.A'


def test_c5_r1():
    # [R1/normal] Força é CAP - SM: 'AAbbbb' (2-4=-2) perde para 'AB' (2-0=2)
    assert Strongest_Extension('Foo', ['AAbbbb', 'AB']) == 'Foo.AB'


def test_c6_r1():
    # [R1/normal] Extensão mais forte no meio da lista é selecionada
    assert Strongest_Extension('Foo', ['aa', 'BBB', 'c']) == 'Foo.BBB'


def test_c7_r1():
    # [R1/normal] Extensão mais forte no final da lista é selecionada
    assert Strongest_Extension('Foo', ['a', 'b', 'CCC']) == 'Foo.CCC'


def test_c8_r1():
    # [R1/normal] Lista com uma única extensão retorna essa extensão
    assert Strongest_Extension('Foo', ['xYz']) == 'Foo.xYz'


def test_c9_r1():
    # [R1/normal] Nome da classe é preservado no formato ClassName.Extensão
    assert Strongest_Extension('Minha_Classe2', ['Ab']) == 'Minha_Classe2.Ab'


def test_c10_r1():
    # [R1/normal] Empate de força entre duas extensões: a primeira na lista é escolhida (ordem invertida em relação ao caso C2)
    assert Strongest_Extension('Foo', ['BB', 'AA']) == 'Foo.BB'


def test_c11_r1():
    # [R1/normal] Empate entre três extensões de mesma força: retorna a primeira
    assert Strongest_Extension('Foo', ['Xy', 'Zw', 'Ab']) == 'Foo.Xy'


def test_c12_r1():
    # [R1/fronteira] Extensão de uma única letra maiúscula (força 1) contra extensão de uma única letra minúscula (força -1): a maiúscula vence
    assert Strongest_Extension('Foo', ['a', 'B']) == 'Foo.B'


def test_c13_r1():
    # [R1/fronteira] Força zero (CAP = SM) não vence força positiva
    assert Strongest_Extension('Foo', ['Ab', 'A']) == 'Foo.A'


def test_c14_r1():
    # [R1/fronteira] Força zero (CAP = SM) é maior que força negativa
    assert Strongest_Extension('Foo', ['ab', 'Ab']) == 'Foo.Ab'


def test_c15_r1():
    # [R1/fronteira] Extensão com força exatamente 0 (um maiúsculo e um minúsculo) é escolhida quando é a única com força não negativa
    assert Strongest_Extension('Foo', ['abc', 'aB']) == 'Foo.aB'


def test_c16_r1():
    # [R1/fronteira] Extensões com caracteres não alfabéticos: apenas letras contam para CAP e SM; '1_2' tem força 0 e '_' tem força 0, empate resolvido pela ordem
    assert Strongest_Extension('Foo', ['1_2', '_']) == 'Foo.1_2'


def test_c17_r1():
    # [R1/fronteira] Extensões com caracteres não alfabéticos não somam força: 'A1_2' tem força 1 e vence '1_2' (força 0)
    assert Strongest_Extension('Foo', ['1_2', 'A1_2']) == 'Foo.A1_2'


def test_c18_r1():
    # [R1/normal] Extensão com muitas maiúsculas vence extensão com poucas maiúsculas mesmo sendo mais longa
    assert Strongest_Extension('Foo', ['ABCDEFGHIJ', 'ZZZZZzzzzzzzzzzzzzzzz']) == 'Foo.ABCDEFGHIJ'


def test_c19_r1():
    # [R1/normal] Extensão com apenas letras minúsculas longas tem força muito negativa e não vence uma extensão com força maior
    assert Strongest_Extension('Foo', ['abcdefghijklmnop', 'b']) == 'Foo.b'


def test_c20_r1():
    # [R1/normal] Entre várias extensões, a de maior força é escolhida mesmo com empates parciais anteriores
    assert Strongest_Extension('Cls', ['aa', 'BB', 'Cc', 'DDD', 'e']) == 'Cls.DDD'


def test_c21_r1():
    # [R1/normal] Exemplo da docstring com extensão 'Cheese' (força -4) e 'StuFfed' (força -3): 'StuFfed' seria escolhida se fosse a única mais forte que as demais, e ainda assim 'SErviNGSliCes' vence
    assert Strongest_Extension('Slices', ['Cheese', 'StuFfed', 'SErviNGSliCes']) == 'Slices.SErviNGSliCes'


def test_c22_r1():
    # [R1/invalida] Lista de extensões vazia: não há extensão a escolher (comportamento de erro esperado)
    with pytest.raises(ValueError):
        Strongest_Extension('Foo', [])
