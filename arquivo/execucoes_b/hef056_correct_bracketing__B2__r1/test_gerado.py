"""Testes gerados pela condição B2 (agente v2) para hef056_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] String com apenas um colchete de abertura não tem fechamento correspondente
    assert correct_bracketing('<') == False


def test_c2_r1():
    # [R1/normal] Par simples de abertura seguido de fechamento
    assert correct_bracketing('<>') == True


def test_c3_r1():
    # [R1/normal] Pares aninhados e sequenciais balanceados
    assert correct_bracketing('<<><>>') == True


def test_c4_r1():
    # [R1/normal] Fechamento antes da abertura torna a sequência incorreta mesmo com mesma quantidade
    assert correct_bracketing('><<>') == False


def test_c5_r1():
    # [R1/fronteira] String vazia não possui brackets, logo todo (zero) abertura tem fechamento correspondente
    assert correct_bracketing('') == True


def test_c6_r1():
    # [R1/normal] Apenas um colchete de fechamento não tem abertura correspondente
    assert correct_bracketing('>') == False


def test_c7_r1():
    # [R1/normal] Dois fechamentos sem nenhuma abertura
    assert correct_bracketing('>>') == False


def test_c8_r1():
    # [R1/normal] Duas aberturas sem fechamento
    assert correct_bracketing('<<') == False


def test_c9_r1():
    # [R1/normal] Dois pares sequenciais independentes
    assert correct_bracketing('<><>') == True


def test_c10_r1():
    # [R1/normal] Pares aninhados simples balanceados
    assert correct_bracketing('<<>>') == True


def test_c11_r1():
    # [R1/normal] Aninhamento de três níveis balanceado
    assert correct_bracketing('<<<>>>') == True


def test_c12_r1():
    # [R1/normal] Três aberturas e apenas dois fechamentos deixam uma abertura sem correspondente
    assert correct_bracketing('<<><') == False


def test_c13_r1():
    # [R1/normal] Fechamento inicial inválido seguido de par balanceado
    assert correct_bracketing('><>') == False


def test_c14_r1():
    # [R1/normal] Abertura seguida de fechamento e depois fechamento extra
    assert correct_bracketing('<>>') == False


def test_c15_r1():
    # [R1/normal] Abertura extra no final após um par válido
    assert correct_bracketing('<><') == False


def test_c16_r1():
    # [R1/normal] Sequência longa de pares aninhados balanceados
    assert correct_bracketing('<<<<>>>><<>>') == True


def test_c17_r1():
    # [R1/normal] Sequência longa com um fechamento a mais no final
    assert correct_bracketing('<<<<>>>><<>>>') == False


def test_c18_r1():
    # [R1/normal] Fechamento antes da abertura em estrutura aninhada
    assert correct_bracketing('<><>>><') == False


def test_c19_r1():
    # [R1/fronteira] Um único par de colchetes é a menor sequência balanceada não vazia
    assert correct_bracketing('<>') == True


def test_c20_r1():
    # [R1/normal] Par aninhado dentro de par sequencial seguido de fechamento extra
    assert correct_bracketing('<<>><>>') == False
