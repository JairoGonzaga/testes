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
    # [R1/normal] Fechamento antes de abertura torna a sequência incorreta, mesmo com a mesma quantidade de colchetes (exemplo da docstring)
    assert correct_bracketing('><<>') == False


def test_c5_r1():
    # [R1/fronteira] String vazia não possui colchetes de abertura sem correspondência, portanto deve retornar True
    assert correct_bracketing('') == True


def test_c6_r1():
    # [R1/normal] Um único colchete de fechamento não possui abertura correspondente e deve retornar False
    assert correct_bracketing('>') == False


def test_c7_r1():
    # [R1/normal] Dois colchetes de abertura seguidos sem fechamento devem retornar False
    assert correct_bracketing('<<') == False


def test_c8_r1():
    # [R1/normal] Dois colchetes de fechamento seguidos sem abertura devem retornar False
    assert correct_bracketing('>>') == False


def test_c9_r1():
    # [R1/normal] Sequência de pares consecutivos (não aninhados) deve retornar True
    assert correct_bracketing('<><><>') == True


def test_c10_r1():
    # [R1/normal] Fechamento extra após pares balanceados deve retornar False
    assert correct_bracketing('<>>') == False


def test_c11_r1():
    # [R1/normal] Abertura extra após pares balanceados deve retornar False
    assert correct_bracketing('<<>') == False


def test_c12_r1():
    # [R1/normal] Par de colchetes sem conteúdo entre eles, seguido de abertura sem fechamento, deve retornar False
    assert correct_bracketing('<><') == False
