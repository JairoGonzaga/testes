"""Testes gerados pela condição B2 (agente v2) para hef056_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] String com apenas um colchete de abertura não tem par de fechamento
    assert correct_bracketing('<') == False


def test_c2_r1():
    # [R1/normal] Par simples de colchetes corretamente fechado
    assert correct_bracketing('<>') == True


def test_c3_r1():
    # [R1/normal] Aninhamento de pares corretamente fechados
    assert correct_bracketing('<<><>>') == True


def test_c4_r1():
    # [R1/normal] Fechamento antes da abertura torna a sequência incorreta
    assert correct_bracketing('><<>') == False


def test_c5_r1():
    # [R1/normal] Apenas um colchete de fechamento não tem par de abertura
    assert correct_bracketing('>') == False


def test_c6_r1():
    # [R1/normal] Dois colchetes de abertura sem fechamento
    assert correct_bracketing('<<') == False


def test_c7_r1():
    # [R1/normal] Dois colchetes de fechamento sem abertura
    assert correct_bracketing('>>') == False


def test_c8_r1():
    # [R1/normal] Dois pares em sequência, cada um corretamente fechado
    assert correct_bracketing('<><>') == True


def test_c9_r1():
    # [R1/normal] Três pares em sequência corretamente fechados
    assert correct_bracketing('<><><>') == True


def test_c10_r1():
    # [R1/normal] Aninhamento profundo corretamente fechado
    assert correct_bracketing('<<<>>>') == True


def test_c11_r1():
    # [R1/normal] Aninhamento de três níveis com um fechamento faltando
    assert correct_bracketing('<<<>>') == False


def test_c12_r1():
    # [R1/normal] Pares corretos seguidos de abertura sem fechamento
    assert correct_bracketing('<><<') == False


def test_c13_r1():
    # [R1/normal] Fechamento extra após pares balanceados
    assert correct_bracketing('<>>') == False


def test_c14_r1():
    # [R1/normal] Fechamento inicial seguido de par balanceado
    assert correct_bracketing('><>') == False


def test_c15_r1():
    # [R1/normal] Par interno fechado, mas o externo não é fechado
    assert correct_bracketing('<<>') == False


def test_c16_r1():
    # [R1/normal] Sequência com aninhamento misto corretamente balanceada
    assert correct_bracketing('<<><<>>>') == True


def test_c17_r1():
    # [R1/normal] Par interno inverte a ordem de fechamento
    assert correct_bracketing('<><>>') == False


def test_c18_r1():
    # [R1/fronteira] String vazia não possui colchetes, logo não há abertura sem fechamento
    assert correct_bracketing('') == True


def test_c19_r1():
    # [R1/fronteira] Um único par no limite mínimo de tamanho válido
    assert correct_bracketing('<>') == True


def test_c20_r1():
    # [R1/fronteira] Fechamento seguido de abertura no limite de comprimento dois
    assert correct_bracketing('><') == False


def test_c21_r1():
    # [R1/fronteira] Abertura no fim sem fechamento logo após um par balanceado
    assert correct_bracketing('<><') == False


def test_c22_r1():
    # [R1/invalida] Entrada que não é string não é coberta pela regra; deve ser rejeitada
    with pytest.raises(TypeError):
        correct_bracketing(None)
