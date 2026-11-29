"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef153_Strongest_Extension."""

import math

import pytest

from alvo import Strongest_Extension


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: extensão mais forte com CAP-SM = -1 entre três candidatas
    r = Strongest_Extension('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed'])
    assert type(r).__name__ == 'str'
    assert r == 'Slices.SErviNGSliCes'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com nome de classe 'my_class' e extensões AA, Be, CC
    r = Strongest_Extension('my_class', ['AA', 'Be', 'CC'])
    assert type(r).__name__ == 'str'
    assert r == 'my_class.AA'


def test_c3_r1():
    # [R1/normal] Única extensão na lista deve ser retornada
    r = Strongest_Extension('Foo', ['Bar'])
    assert type(r).__name__ == 'str'
    assert r == 'Foo.Bar'


def test_c4_r1():
    # [R1/normal] Extensão totalmente maiúscula tem a maior força entre candidatas mistas
    r = Strongest_Extension('Cls', ['abc', 'XYZ', 'Mm'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.XYZ'


def test_c5_r1():
    # [R1/normal] Extensão totalmente minúscula tem a menor força e não deve ser escolhida quando há alternativas
    r = Strongest_Extension('Cls', ['abc', 'Ab'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.Ab'


def test_c6_r1():
    # [R1/normal] Força calculada como CAP - SM: a extensão com mais maiúsculas que minúsculas vence mesmo com nome mais longo
    r = Strongest_Extension('Cls', ['ABCd', 'AAAbbb'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.ABCd'


def test_c7_r1():
    # [R1/normal] Nome de classe com caracteres não alfabéticos é apenas concatenado na saída
    r = Strongest_Extension('my_class_2', ['Ab', 'CD'])
    assert type(r).__name__ == 'str'
    assert r == 'my_class_2.CD'


def test_c8_r1():
    # [R1/normal] Extensões com dígitos e símbolos: apenas letras maiúsculas e minúsculas contam
    r = Strongest_Extension('Cls', ['A1B2', 'CD!!'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.A1B2'


def test_c9_r1():
    # [R1/normal] Extensão de maior força aparece no meio da lista
    r = Strongest_Extension('Cls', ['aa', 'BBB', 'cc'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.BBB'


def test_c10_r1():
    # [R1/normal] Extensão de maior força aparece no fim da lista
    r = Strongest_Extension('Cls', ['aa', 'bb', 'CCC'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.CCC'


def test_c11_r1():
    # [R1/fronteira] Empate de força entre duas extensões: deve ser escolhida a primeira da lista (ambas com força 0)
    r = Strongest_Extension('Cls', ['Ab', 'Ba'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.Ab'


def test_c12_r1():
    # [R1/fronteira] Empate de força entre três extensões: escolher a primeira
    r = Strongest_Extension('Cls', ['XY', 'ZW', 'Qr'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.XY'


def test_c13_r1():
    # [R1/fronteira] Empate no topo com uma extensão de força menor depois: deve vencer a primeira do empate
    r = Strongest_Extension('Cls', ['AB', 'CD', 'ef'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.AB'


def test_c14_r1():
    # [R1/fronteira] Extensão com força zero (CAP == SM) contra extensão com força positiva
    r = Strongest_Extension('Cls', ['Ab', 'A'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.A'


def test_c15_r1():
    # [R1/fronteira] Extensão com força negativa exatamente -1 contra força 0
    r = Strongest_Extension('Cls', ['aB', 'Ab'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.aB'


def test_c16_r1():
    # [R1/fronteira] Extensão de uma única letra maiúscula contra uma de uma letra minúscula
    r = Strongest_Extension('Cls', ['a', 'B'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.B'


def test_c17_r1():
    # [R1/fronteira] Extensão de uma única letra minúscula seguida de uma sem letras: sem letras tem força 0 e vence
    r = Strongest_Extension('Cls', ['a', '12'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.12'


def test_c18_r1():
    # [R1/fronteira] Extensão vazia como única candidata
    r = Strongest_Extension('Cls', [''])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.'


def test_c19_r1():
    # [R1/fronteira] Extensão vazia contra extensão com força negativa
    r = Strongest_Extension('Cls', ['', 'aa'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.'


def test_c20_r1():
    # [R1/invalida] Lista de extensões vazia: as regras não definem o resultado, deve ser tratado como entrada inválida
    r = Strongest_Extension('Cls', [])
    assert type(r).__name__ == 'str'
    assert r == 'Cls'


def test_c21_r1():
    # [R1/invalida] Nome de classe vazio com extensões válidas: saída deve iniciar com ponto
    r = Strongest_Extension('', ['Ab'])
    assert type(r).__name__ == 'str'
    assert r == '.Ab'


def test_c22_r1():
    # [R1/invalida] Extensões passadas como tupla em vez de lista: entrada fora do domínio da assinatura
    r = Strongest_Extension('Cls', ('Ab', 'CD'))
    assert type(r).__name__ == 'str'
    assert r == 'Cls.CD'
