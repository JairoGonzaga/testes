"""Testes gerados pela condição B2 (agente v2) para hef153_Strongest_Extension."""

import math

import pytest

from alvo import Strongest_Extension


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'SErviNGSliCes' tem CAP=8 e SM=6 (força 2)? Aqui a força correta é CAP-SM; o caso verifica a escolha do mais forte com os exemplos da docstring
    assert Strongest_Extension('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed']) == 'Slices.SErviNGSliCes'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com a classe 'my_class' e extensões ['AA', 'Be', 'CC']: 'AA' e 'CC' têm força 2 e 'Be' tem força -1; deve ser escolhida a primeira com força 2
    assert Strongest_Extension('my_class', ['AA', 'Be', 'CC']) == 'my_class.AA'


def test_c3_r1():
    # [R1/normal] Extensão com apenas maiúsculas tem a maior força possível entre extensões de mesmo comprimento
    assert Strongest_Extension('Base', ['abc', 'XYZ', 'mNo']) == 'Base.XYZ'


def test_c4_r1():
    # [R1/normal] Extensão apenas com minúsculas tem força negativa e perde para uma extensão com pelo menos uma maiúscula
    assert Strongest_Extension('Base', ['abcdef', 'A']) == 'Base.A'


def test_c5_r1():
    # [R1/normal] Extensão com maiúsculas e minúsculas misturadas: a força é CAP - SM e deve ser comparada corretamente
    assert Strongest_Extension('Base', ['AbCdEfG', 'ABcd']) == 'Base.ABcd'


def test_c6_r1():
    # [R1/normal] A força é CAP - SM e não apenas CAP: extensão com mais maiúsculas mas muito mais minúsculas perde
    assert Strongest_Extension('Base', ['ABcdefgh', 'ABC']) == 'Base.ABC'


def test_c7_r1():
    # [R1/normal] Extensão com mais minúsculas que maiúsculas pode ser a mais forte se as demais forem ainda piores
    assert Strongest_Extension('Base', ['abcD', 'xxxxxY']) == 'Base.abcD'


def test_c8_r1():
    # [R1/normal] Lista com uma única extensão deve retornar essa extensão
    assert Strongest_Extension('Base', ['Única']) == 'Base.Única'


def test_c9_r1():
    # [R1/normal] Extensão mais forte no fim da lista é escolhida
    assert Strongest_Extension('Base', ['abc', 'de', 'FGHI']) == 'Base.FGHI'


def test_c10_r1():
    # [R1/normal] Extensão mais forte no meio da lista é escolhida
    assert Strongest_Extension('Base', ['ab', 'CDE', 'xyz']) == 'Base.CDE'


def test_c11_r1():
    # [R1/normal] Nome da classe é concatenado com ponto e o nome da extensão sem alteração de caixa
    assert Strongest_Extension('MinhaClasse', ['aBc']) == 'MinhaClasse.aBc'


def test_c12_r1():
    # [R1/fronteira] Empate de força entre duas extensões: deve ser escolhida a que vem primeiro na lista
    assert Strongest_Extension('Base', ['AB', 'CD']) == 'Base.AB'


def test_c13_r1():
    # [R1/fronteira] Empate de força entre extensões de comprimentos diferentes: prevalece a primeira na lista
    assert Strongest_Extension('Base', ['Ab', 'CDEF']) == 'Base.Ab'


def test_c14_r1():
    # [R1/fronteira] Empate entre três extensões de força igual: escolhe a primeira
    assert Strongest_Extension('Base', ['X', 'Y', 'Z']) == 'Base.X'


def test_c15_r1():
    # [R1/fronteira] Força zero (CAP = SM) empatada com outra de força zero: a primeira é escolhida
    assert Strongest_Extension('Base', ['Ab', 'aB']) == 'Base.Ab'


def test_c16_r1():
    # [R1/fronteira] Força zero versus força -1: a de força zero é mais forte
    assert Strongest_Extension('Base', ['ab', 'Ab']) == 'Base.Ab'


def test_c17_r1():
    # [R1/fronteira] Força exatamente -1 versus -2: -1 é mais forte, independentemente da posição
    assert Strongest_Extension('Base', ['abc', 'ab']) == 'Base.ab'


def test_c18_r1():
    # [R1/fronteira] Extensão vazia (força 0) versus extensão só com minúsculas (força negativa): a vazia vence
    assert Strongest_Extension('Base', ['abc', '']) == 'Base.'


def test_c19_r1():
    # [R1/fronteira] Extensão de uma única maiúscula (força 1) versus extensão com duas maiúsculas e uma minúscula (força 1): empate, vence a primeira
    assert Strongest_Extension('Base', ['A', 'ABa']) == 'Base.A'


def test_c20_r1():
    # [R1/normal] Caracteres não alfabéticos (dígitos e underscore) não contam como maiúsculas nem minúsculas
    assert Strongest_Extension('Base', ['A1_2', 'AB']) == 'Base.AB'


def test_c21_r1():
    # [R1/normal] Classe com nome vazio ainda produz a concatenação com ponto
    assert Strongest_Extension('', ['AB']) == '.AB'


def test_c22_r1():
    # [R1/invalida] Lista de extensões vazia não define extensão mais forte
    with pytest.raises(ValueError):
        Strongest_Extension('Base', [])
