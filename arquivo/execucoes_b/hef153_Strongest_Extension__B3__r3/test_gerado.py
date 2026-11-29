"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef153_Strongest_Extension."""

import math

import pytest

from alvo import Strongest_Extension


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: extensão mais forte com força -1 entre três candidatas
    r = Strongest_Extension('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed'])
    assert type(r).__name__ == 'str'
    assert r == 'Slices.SErviNGSliCes'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com nome de classe my_class e extensões AA (força 2), Be (força -1), CC (força 2)
    r = Strongest_Extension('my_class', ['AA', 'Be', 'CC'])
    assert type(r).__name__ == 'str'
    assert r == 'my_class.AA'


def test_c3_r1():
    # [R1/normal] Extensão única na lista deve ser retornada como a mais forte
    r = Strongest_Extension('Foo', ['Bar'])
    assert type(r).__name__ == 'str'
    assert r == 'Foo.Bar'


def test_c4_r1():
    # [R1/normal] Extensão com apenas letras maiúsculas tem a maior força possível e deve vencer as demais
    r = Strongest_Extension('Base', ['abc', 'XYZ', 'dE'])
    assert type(r).__name__ == 'str'
    assert r == 'Base.XYZ'


def test_c5_r1():
    # [R1/normal] Extensão com apenas letras minúsculas tem força negativa e não deve ser escolhida se houver alternativa melhor
    r = Strongest_Extension('Base', ['abcd', 'Ab'])
    assert type(r).__name__ == 'str'
    assert r == 'Base.Ab'


def test_c6_r1():
    # [R1/normal] Extensão com nome misto de maiúsculas e minúsculas vence outra com mais minúsculas
    r = Strongest_Extension('Cls', ['aBCd', 'eeeeF'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.aBCd'


def test_c7_r1():
    # [R1/normal] Maior força aparece no meio da lista e deve ser selecionada
    r = Strongest_Extension('Cls', ['aa', 'BBB', 'cc'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.BBB'


def test_c8_r1():
    # [R1/normal] Maior força aparece no fim da lista e deve ser selecionada
    r = Strongest_Extension('Cls', ['aa', 'bb', 'CCCC'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.CCCC'


def test_c9_r1():
    # [R1/normal] Nome da classe com letras maiúsculas e minúsculas deve ser preservado na saída
    r = Strongest_Extension('MyClass', ['Ab'])
    assert type(r).__name__ == 'str'
    assert r == 'MyClass.Ab'


def test_c10_r1():
    # [R1/normal] Extensões com caracteres não alfabéticos: contam-se apenas maiúsculas e minúsculas
    r = Strongest_Extension('Cls', ['A1B2', 'CD'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.A1B2'


def test_c11_r1():
    # [R1/normal] Extensão com underscore e dígitos ao lado de letras maiúsculas
    r = Strongest_Extension('Cls', ['X_Y_9', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.X_Y_9'


def test_c12_r1():
    # [R1/normal] Duas extensões com força negativa; deve ser escolhida a menos negativa
    r = Strongest_Extension('Cls', ['abc', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.ab'


def test_c13_r1():
    # [R1/normal] Maior força é obtida por extensão com mais maiúsculas que minúsculas, comparando com extensão de mesmo tamanho
    r = Strongest_Extension('Cls', ['ABc', 'AbC', 'aBc'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.ABc'


def test_c14_r1():
    # [R1/normal] Comparação de forças entre extensões de comprimentos diferentes
    r = Strongest_Extension('Cls', ['ABCDEFghij', 'XYZ'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.XYZ'


def test_c15_r1():
    # [R1/fronteira] Empate de força: deve ser escolhida a primeira na lista (extremos iguais, primeiro índice)
    r = Strongest_Extension('Cls', ['AB', 'CD'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.AB'


def test_c16_r1():
    # [R1/fronteira] Empate de força entre três extensões: escolhe a de menor índice
    r = Strongest_Extension('Cls', ['aB', 'Ab', 'XY'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.XY'


def test_c17_r1():
    # [R1/fronteira] Empate com força zero: escolhe a primeira
    r = Strongest_Extension('Cls', ['Ab', 'aB'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.Ab'


def test_c18_r1():
    # [R1/fronteira] Extensão de comprimento 1 com maiúscula versus minúscula: força +1 contra -1
    r = Strongest_Extension('Cls', ['a', 'A'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.A'


def test_c19_r1():
    # [R1/fronteira] Extensão de string vazia com força zero contra extensão de força negativa
    r = Strongest_Extension('Cls', ['abc', ''])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.'


def test_c20_r1():
    # [R1/fronteira] Lista com uma única extensão de string vazia
    r = Strongest_Extension('Cls', [''])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.'


def test_c21_r1():
    # [R1/fronteira] Extensão com força exatamente igual à de outra de comprimento diferente
    r = Strongest_Extension('Cls', ['ABc', 'ABCD'])
    assert type(r).__name__ == 'str'
    assert r == 'Cls.ABCD'
