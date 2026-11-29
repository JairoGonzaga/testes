"""Testes gerados pela condição B (agente) para hef056_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] Um único colchete de abertura sem fechamento deve retornar False (exemplo da docstring)
    assert correct_bracketing('<') == False


def test_c2_r1():
    # [R1/normal] Par simples de abertura e fechamento deve retornar True (exemplo da docstring)
    assert correct_bracketing('<>') == True


def test_c3_r1():
    # [R1/normal] Sequência com pares aninhados e consecutivos balanceados deve retornar True (exemplo da docstring)
    assert correct_bracketing('<<><>>') == True


def test_c4_r1():
    # [R1/normal] Fechamento antes de qualquer abertura deve retornar False (exemplo da docstring)
    assert correct_bracketing('><<>') == False


def test_c5_r1():
    # [R1/fronteira] String vazia não possui colchetes, logo todo colchete de abertura (nenhum) tem correspondente; deve retornar True
    assert correct_bracketing('') == True


def test_c6_r1():
    # [R1/normal] Apenas um colchete de fechamento sem abertura deve retornar False
    assert correct_bracketing('>') == False


def test_c7_r1():
    # [R1/normal] Duas aberturas seguidas sem fechamento deve retornar False
    assert correct_bracketing('<<') == False


def test_c8_r1():
    # [R1/normal] Duas aberturas seguidas de dois fechamentos deve retornar True
    assert correct_bracketing('<<>>') == True


def test_c9_r1():
    # [R1/normal] Pares consecutivos balanceados deve retornar True
    assert correct_bracketing('<><>') == True


def test_c10_r1():
    # [R1/normal] Dois fechamentos e uma abertura, com saldo final incorreto, deve retornar False
    assert correct_bracketing('<><>>') == False


def test_c11_r1():
    # [R1/normal] Par balanceado seguido de fechamento extra deve retornar False
    assert correct_bracketing('<>>') == False


def test_c12_r1():
    # [R1/normal] Fechamento precedendo abertura, mesmo com saldo final zero, deve retornar False
    assert correct_bracketing('><') == False
