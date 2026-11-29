"""Testes gerados pela condição B2 (agente v2) para hef056_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] String com um único '<' sem fechamento deve retornar False
    assert correct_bracketing('<') == False


def test_c2_r1():
    # [R1/normal] Par simples '<>' deve retornar True
    assert correct_bracketing('<>') == True


def test_c3_r1():
    # [R1/normal] Brackets aninhados e balanceados '<<><>>' devem retornar True
    assert correct_bracketing('<<><>>') == True


def test_c4_r1():
    # [R1/normal] '>' antes de '<' (fechamento sem abertura correspondente) deve retornar False
    assert correct_bracketing('><<>') == False


def test_c5_r1():
    # [R1/normal] Um único '>' sem abertura deve retornar False
    assert correct_bracketing('>') == False


def test_c6_r1():
    # [R1/normal] Dois '<' sem fechamento deve retornar False
    assert correct_bracketing('<<') == False


def test_c7_r1():
    # [R1/normal] Dois '>' sem abertura deve retornar False
    assert correct_bracketing('>>') == False


def test_c8_r1():
    # [R1/normal] Dois pares sequenciais '<><>' devem retornar True
    assert correct_bracketing('<><>') == True


def test_c9_r1():
    # [R1/normal] Três pares aninhados '<<<>>>' devem retornar True
    assert correct_bracketing('<<<>>>') == True


def test_c10_r1():
    # [R1/normal] Aninhamento com fechamento antes da abertura interna '<><' deve retornar False (um '<' sobra)
    assert correct_bracketing('<><') == False


def test_c11_r1():
    # [R1/normal] Abertura extra no meio '<<>' deve retornar False
    assert correct_bracketing('<<>') == False


def test_c12_r1():
    # [R1/normal] Fechamento extra no final '<>>' deve retornar False
    assert correct_bracketing('<>>') == False


def test_c13_r1():
    # [R1/normal] Par invertido '><' deve retornar False
    assert correct_bracketing('><') == False


def test_c14_r1():
    # [R1/normal] Sequência de fechamentos seguida de abertura '>><<' deve retornar False
    assert correct_bracketing('>><<') == False


def test_c15_r1():
    # [R1/normal] Aninhamento profundo balanceado '<<<<>>>>' deve retornar True
    assert correct_bracketing('<<<<>>>>') == True


def test_c16_r1():
    # [R1/normal] Combinação balanceada '<><<>>' deve retornar True
    assert correct_bracketing('<><<>>') == True


def test_c17_r1():
    # [R1/normal] Par fechado seguido de abertura sem fechamento '<>< ' deve retornar False
    assert correct_bracketing('<><') == False


def test_c18_r1():
    # [R1/normal] Fechamento antes de abertura com par válido depois '><>' deve retornar False
    assert correct_bracketing('><>') == False


def test_c19_r1():
    # [R1/fronteira] String vazia não possui brackets, sem aberturas pendentes, deve retornar True
    assert correct_bracketing('') == True


def test_c20_r1():
    # [R1/fronteira] Menor entrada não vazia que é válida, um par '<>', limite entre inválido e válido
    assert correct_bracketing('<>') == True


def test_c21_r1():
    # [R1/fronteira] Abertura seguida de fechamento em posição deslocada '<>>' (limite de sobra de fechamento) deve retornar False
    assert correct_bracketing('<>>') == False


def test_c22_r1():
    # [R1/invalida] Entrada None não é string; a função deve falhar ao processá-la
    with pytest.raises(TypeError):
        correct_bracketing(None)
