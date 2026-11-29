"""Testes gerados pela condição B (agente) para hef061_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] Um único parêntese de abertura não tem par de fechamento, retorna False
    assert correct_bracketing('(') == False


def test_c2_r1():
    # [R1/normal] Par simples de parênteses correspondentes retorna True
    assert correct_bracketing('()') == True


def test_c3_r1():
    # [R1/normal] Parênteses aninhados e balanceados retornam True
    assert correct_bracketing('(()())') == True


def test_c4_r1():
    # [R1/normal] Fechamento antes de abertura, mesmo com quantidade igual, retorna False
    assert correct_bracketing(')(()') == False


def test_c5_r1():
    # [R1/fronteira] String vazia não possui brackets desbalanceados e retorna True
    assert correct_bracketing('') == True


def test_c6_r1():
    # [R1/fronteira] Um único parêntese de fechamento não tem abertura correspondente, retorna False
    assert correct_bracketing(')') == False


def test_c7_r1():
    # [R1/normal] Dois pares sequenciais balanceados retornam True
    assert correct_bracketing('()()') == True


def test_c8_r1():
    # [R1/normal] Abertura extra sem fechamento no final retorna False
    assert correct_bracketing('(()') == False


def test_c9_r1():
    # [R1/normal] Fechamento extra após pares balanceados retorna False
    assert correct_bracketing('())') == False


def test_c10_r1():
    # [R1/normal] Múltiplos níveis de aninhamento balanceados retornam True
    assert correct_bracketing('((()))') == True


def test_c11_r1():
    # [R1/normal] Fechamento antes de abertura em posição intermediária retorna False
    assert correct_bracketing('())(') == False
