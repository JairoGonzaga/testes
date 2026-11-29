"""Testes gerados pela condição B (agente) para hef056_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] Um único colchete de abertura sem fechamento deve retornar False (exemplo da docstring)
    assert correct_bracketing('<') == False


def test_c2_r1():
    # [R1/normal] Par simples de colchetes correspondentes deve retornar True (exemplo da docstring)
    assert correct_bracketing('<>') == True


def test_c3_r1():
    # [R1/normal] Colchetes aninhados e balanceados devem retornar True (exemplo da docstring)
    assert correct_bracketing('<<><>>') == True


def test_c4_r1():
    # [R1/normal] Fechamento antes da abertura correspondente deve retornar False (exemplo da docstring)
    assert correct_bracketing('><<>') == False


def test_c5_r1():
    # [R1/fronteira] String vazia não possui colchetes de abertura sem correspondente, deve retornar True
    assert correct_bracketing('') == True


def test_c6_r1():
    # [R1/normal] Apenas um colchete de fechamento não tem abertura correspondente, deve retornar False
    assert correct_bracketing('>') == False


def test_c7_r1():
    # [R1/normal] Múltiplas aberturas sem fechamento suficiente devem retornar False
    assert correct_bracketing('<<>') == False


def test_c8_r1():
    # [R1/normal] Múltiplos pares sequenciais balanceados devem retornar True
    assert correct_bracketing('<><><>') == True


def test_c9_r1():
    # [R1/normal] Muitas aberturas seguidas de fechamentos, em quantidade igual, devem retornar True
    assert correct_bracketing('<<<>>>') == True


def test_c10_r1():
    # [R1/normal] Fechamento extra no final após pares balanceados deve retornar False
    assert correct_bracketing('<>>') == False
