"""Testes gerados pela condição B2 (agente v2) para hef061_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] Um único parêntese de abertura não tem fechamento correspondente, retorna False
    assert correct_bracketing('(') == False


def test_c2_r1():
    # [R1/normal] Par simples de parênteses bem formado retorna True
    assert correct_bracketing('()') == True


def test_c3_r1():
    # [R1/normal] Parênteses aninhados e balanceados retornam True
    assert correct_bracketing('(()())') == True


def test_c4_r1():
    # [R1/normal] Fechamento antes de abertura (')(' inicial) torna a sequência inválida, retorna False
    assert correct_bracketing(')(()') == False


def test_c5_r1():
    # [R1/fronteira] String vazia não possui brackets abertos sem fechamento, retorna True
    assert correct_bracketing('') == True


def test_c6_r1():
    # [R1/normal] Apenas um parêntese de fechamento não tem abertura correspondente, retorna False
    assert correct_bracketing(')') == False


def test_c7_r1():
    # [R1/normal] Apenas parênteses de abertura repetidos, sem fechamento, retorna False
    assert correct_bracketing('(((') == False


def test_c8_r1():
    # [R1/normal] Apenas parênteses de fechamento repetidos, sem abertura, retorna False
    assert correct_bracketing(')))') == False


def test_c9_r1():
    # [R1/normal] Dois pares consecutivos e independentes retornam True
    assert correct_bracketing('()()') == True


def test_c10_r1():
    # [R1/normal] Pares consecutivos seguidos de fechamento extra retornam False
    assert correct_bracketing('()())') == False


def test_c11_r1():
    # [R1/normal] Aninhamento profundo e balanceado retorna True
    assert correct_bracketing('((((()))))') == True


def test_c12_r1():
    # [R1/normal] Aninhamento profundo com um fechamento faltando retorna False
    assert correct_bracketing('((((())))') == False


def test_c13_r1():
    # [R1/normal] Par de fechamento antes da abertura no meio da sequência retorna False
    assert correct_bracketing('())(') == False


def test_c14_r1():
    # [R1/normal] Mistura de pares aninhados e sequenciais balanceados retorna True
    assert correct_bracketing('(()())()') == True


def test_c15_r1():
    # [R1/normal] Sequência com abertura ao final não fechada retorna False
    assert correct_bracketing('()()(') == False


def test_c16_r1():
    # [R1/fronteira] Par mínimo de fechamento seguido de abertura, sem balanceamento, retorna False
    assert correct_bracketing(')(') == False


def test_c17_r1():
    # [R1/fronteira] Dois parênteses de abertura seguidos de dois de fechamento aninhados retornam True
    assert correct_bracketing('(())') == True


def test_c18_r1():
    # [R1/fronteira] Um par de fechamento seguido de um par de abertura e fechamento retorna False
    assert correct_bracketing('))((') == False


def test_c19_r1():
    # [R1/normal] Vários pares independentes sem aninhamento retornam True
    assert correct_bracketing('()()()()') == True


def test_c20_r1():
    # [R1/normal] Aninhamento em zigue-zague balanceado retorna True
    assert correct_bracketing('(()(()))') == True


def test_c21_r1():
    # [R1/normal] Sequência com excesso de fechamento no final, após balanceamento, retorna False
    assert correct_bracketing('(())))') == False
