"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef061_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] Um único parêntese de abertura não tem fechamento correspondente
    r = correct_bracketing('(')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Par simples de parênteses balanceado
    r = correct_bracketing('()')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Parênteses aninhados e sequenciais balanceados
    r = correct_bracketing('(()())')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Fechamento aparece antes da abertura, mesmo com quantidade igual
    r = correct_bracketing(')(')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] Abertura ao final sem fechamento, com um par válido antes
    r = correct_bracketing(')(()')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Um único parêntese de fechamento sem abertura
    r = correct_bracketing(')')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Dois parênteses de abertura sem fechamento
    r = correct_bracketing('((')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] Dois pares em sequência, balanceados
    r = correct_bracketing('()()')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] Aninhamento profundo balanceado de três níveis
    r = correct_bracketing('((()))')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Aninhamento em que um fechamento extra aparece no meio e quebra o balanço
    r = correct_bracketing('(()))(')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] Par interno fechado mas par externo não fechado
    r = correct_bracketing('(()')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Sequência de fechamentos seguida de abertura, sem balanço
    r = correct_bracketing('))((')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Par de fechamento seguido de par de abertura, balanceado por partes
    r = correct_bracketing('(())()')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/fronteira] Entrada vazia: não há abertura sem fechamento, deve ser balanceada
    r = correct_bracketing('')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] Entrada com um par válido seguido de um par inválido invertido
    r = correct_bracketing('())(')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] Entrada com um par válido seguido de uma abertura pendente
    r = correct_bracketing('()(')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/invalida] Caractere fora do alfabeto '(' e ')' — comportamento não definido pelas regras, mantido fora
    r = correct_bracketing('a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Par duplo aninhado com fechamento correto, mais longo
    r = correct_bracketing('(()(()))')
    assert type(r).__name__ == 'bool'
    assert r == True
