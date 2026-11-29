"""Testes gerados pela condição B2 (agente v2) para hef153_Strongest_Extension."""

import math

import pytest

from alvo import Strongest_Extension


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'SErviNGSliCes' tem força -1 e é a mais forte entre as três
    assert Strongest_Extension('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed']) == 'Slices.SErviNGSliCes'


def test_c2_r1():
    # [R1/normal] Exemplo do enunciado: 'AA' tem força 2 e é a mais forte entre ['AA', 'Be', 'CC']
    assert Strongest_Extension('my_class', ['AA', 'Be', 'CC']) == 'my_class.AA'


def test_c3_r1():
    # [R1/normal] Uma única extensão deve ser retornada como a mais forte
    assert Strongest_Extension('Foo', ['bar']) == 'Foo.bar'


def test_c4_r1():
    # [R1/normal] Extensão com mais maiúsculas que minúsculas vence outra com força menor
    assert Strongest_Extension('Cls', ['abc', 'ABc']) == 'Cls.ABc'


def test_c5_r1():
    # [R1/normal] Extensão composta só de maiúsculas (força = tamanho) vence extensões com minúsculas
    assert Strongest_Extension('Cls', ['abcdef', 'XYZ', 'Qq']) == 'Cls.XYZ'


def test_c6_r1():
    # [R1/normal] Extensão composta só de minúsculas tem força negativa e perde para qualquer outra
    assert Strongest_Extension('Cls', ['abc', 'a1']) == 'Cls.a1'


def test_c7_r1():
    # [R1/normal] Caracteres que não são letras (dígitos, underscore) não contam para CAP nem SM
    assert Strongest_Extension('Cls', ['A_1_2_3', 'AB']) == 'Cls.A_1_2_3'


def test_c8_r1():
    # [R1/normal] Extensão com força maior no meio da lista é escolhida (não a primeira nem a última)
    assert Strongest_Extension('Cls', ['aa', 'BBBB', 'Cc']) == 'Cls.BBBB'


def test_c9_r1():
    # [R1/normal] Extensão com força positiva maior é escolhida frente a força zero
    assert Strongest_Extension('Cls', ['Ab', 'XY']) == 'Cls.XY'


def test_c10_r1():
    # [R1/normal] Nome da classe é concatenado literalmente com ponto e a extensão
    assert Strongest_Extension('Minha_Classe2', ['Ext']) == 'Minha_Classe2.Ext'


def test_c11_r1():
    # [R1/fronteira] Empate de força: retorna a primeira extensão da lista (ambas com força 0)
    assert Strongest_Extension('Cls', ['Ab', 'Cd']) == 'Cls.Ab'


def test_c12_r1():
    # [R1/fronteira] Empate de força entre duas extensões de força -1: retorna a primeira
    assert Strongest_Extension('Cls', ['ab', 'cd']) == 'Cls.ab'


def test_c13_r1():
    # [R1/fronteira] Empate no topo com uma extensão mais fraca no meio: retorna a primeira do empate
    assert Strongest_Extension('Cls', ['AAb', 'aaa', 'BBc']) == 'Cls.AAb'


def test_c14_r1():
    # [R1/fronteira] Empate entre a última e a penúltima: retorna a que vem primeiro na lista
    assert Strongest_Extension('Cls', ['zz', 'AA', 'BB']) == 'Cls.AA'


def test_c15_r1():
    # [R1/fronteira] Força zero (CAP = SM) é diferente de força negativa: 'Aa' (0) vence 'aaa' (-3)
    assert Strongest_Extension('Cls', ['aaa', 'Aa']) == 'Cls.Aa'


def test_c16_r1():
    # [R1/fronteira] Força exatamente +1 vence força 0
    assert Strongest_Extension('Cls', ['Aa', 'A']) == 'Cls.A'


def test_c17_r1():
    # [R1/fronteira] Extensão de uma só letra minúscula (força -1) contra vazio de maiúsculas
    assert Strongest_Extension('Cls', ['a', 'bb']) == 'Cls.a'


def test_c18_r1():
    # [R1/normal] Nome de classe vazio ainda produz o formato ClassName.Extensao
    assert Strongest_Extension('', ['AB']) == '.AB'


def test_c19_r1():
    # [R1/invalida] Lista de extensões vazia não define extensão mais forte
    with pytest.raises(ValueError):
        Strongest_Extension('Cls', [])


def test_c20_r1():
    # [R1/invalida] Lista de extensões ausente (None) não pode ser processada
    with pytest.raises(TypeError):
        Strongest_Extension('Cls', None)


def test_c21_r1():
    # [R1/invalida] Nome da classe não sendo string não pode ser usado na formatação esperada
    with pytest.raises(TypeError):
        Strongest_Extension(123, ['AB'])
