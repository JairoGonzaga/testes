"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef061_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] Um único parêntese de abertura sem fechamento retorna False
    r = correct_bracketing('(')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Par simples de parênteses balanceado retorna True
    r = correct_bracketing('()')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Pares aninhados balanceados retornam True
    r = correct_bracketing('(()())')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Fechamento antes da abertura seguido de abertura sem fechamento retorna False
    r = correct_bracketing(')(()')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/fronteira] String vazia não possui parênteses e é considerada balanceada
    r = correct_bracketing('')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/fronteira] Um único parêntese de fechamento não tem abertura correspondente
    r = correct_bracketing(')')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Dois parênteses de abertura seguidos sem fechamento retornam False
    r = correct_bracketing('((')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] Dois fechamentos seguidos sem abertura retornam False
    r = correct_bracketing('))')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Dois pares em sequência, sem aninhamento, retornam True
    r = correct_bracketing('()()')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Aninhamento profundo balanceado retorna True
    r = correct_bracketing('((()))')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Aninhamento profundo com um fechamento a menos retorna False
    r = correct_bracketing('((())')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Aninhamento profundo com um fechamento a mais retorna False
    r = correct_bracketing('(()))')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] Par interno fechado mas externo aberto retorna False
    r = correct_bracketing('(()')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Fechamento no início, mesmo com contagem total igual, retorna False
    r = correct_bracketing(')(')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] Combinação de sequências balanceadas em série e aninhadas retorna True
    r = correct_bracketing('(()())()')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] Par aberto no meio de sequência balanceada retorna False
    r = correct_bracketing('()(()')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Par de fechamento extra após sequência balanceada retorna False
    r = correct_bracketing('()())')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] Aninhamento em múltiplos níveis balanceado retorna True
    r = correct_bracketing('(()(()))')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] Fechamento antecipado no meio da string retorna False
    r = correct_bracketing('())(')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/fronteira] Par balanceado seguido de um único parêntese de abertura retorna False
    r = correct_bracketing('()(')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] Sequência de pares vazios em série retorna True
    r = correct_bracketing('()()()')
    assert type(r).__name__ == 'bool'
    assert r == True
