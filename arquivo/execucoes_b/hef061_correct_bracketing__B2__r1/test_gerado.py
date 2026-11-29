"""Testes gerados pela condição B2 (agente v2) para hef061_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] Um único parêntese de abertura não tem par de fechamento, retorna False
    assert correct_bracketing('(') == False


def test_c2_r1():
    # [R1/normal] Par simples '()' está corretamente fechado, retorna True
    assert correct_bracketing('()') == True


def test_c3_r1():
    # [R1/normal] Parênteses aninhados e balanceados '(()())', retorna True
    assert correct_bracketing('(()())') == True


def test_c4_r1():
    # [R1/normal] Fechamento antes da abertura ')(()' é inválido, retorna False
    assert correct_bracketing(')(()') == False


def test_c5_r1():
    # [R1/fronteira] String vazia não possui brackets; todo (zero) abertura tem fechamento correspondente, retorna True
    assert correct_bracketing('') == True


def test_c6_r1():
    # [R1/normal] Um único parêntese de fechamento não tem abertura correspondente, retorna False
    assert correct_bracketing(')') == False


def test_c7_r1():
    # [R1/normal] Dois parênteses de abertura sem fechamento '((' , retorna False
    assert correct_bracketing('((') == False


def test_c8_r1():
    # [R1/normal] Dois parênteses de fechamento sem abertura '))', retorna False
    assert correct_bracketing('))') == False


def test_c9_r1():
    # [R1/normal] Dois pares sequenciais '()()' , retorna True
    assert correct_bracketing('()()') == True


def test_c10_r1():
    # [R1/normal] Aninhamento profundo '((()))' , retorna True
    assert correct_bracketing('((()))') == True


def test_c11_r1():
    # [R1/normal] Aninhamento profundo sem um fechamento '((())' , retorna False
    assert correct_bracketing('((())') == False


def test_c12_r1():
    # [R1/normal] Combinação de pares fechados seguidos de um aberto sobrando '()(', retorna False
    assert correct_bracketing('()(') == False


def test_c13_r1():
    # [R1/normal] Pares fechados seguidos de fechamento extra '())', retorna False
    assert correct_bracketing('())') == False


def test_c14_r1():
    # [R1/normal] Sequência de pares aninhados e sequenciais '(())()' , retorna True
    assert correct_bracketing('(())()') == True


def test_c15_r1():
    # [R1/normal] Fechamento inválido no meio de sequência balanceada ')()(' , retorna False
    assert correct_bracketing(')()(') == False


def test_c16_r1():
    # [R1/normal] Aninhamento com um par interno aberto e não fechado '(()' , retorna False
    assert correct_bracketing('(()') == False


def test_c17_r1():
    # [R1/normal] Par fechado seguido de par que fecha antes de abrir ')()(' já coberto; aqui '()())' com fechamento extra no final, retorna False
    assert correct_bracketing('()())') == False


def test_c18_r1():
    # [R1/normal] Muitos pares sequenciais '()()()()' , retorna True
    assert correct_bracketing('()()()()') == True


def test_c19_r1():
    # [R1/normal] Aninhamento de três níveis com sequência '((()()))' , retorna True
    assert correct_bracketing('((()()))') == True


def test_c20_r1():
    # [R1/fronteira] Abertura seguida de fechamento no limite mínimo de tamanho par '()' já coberto; aqui '(()' com abertura excedente no limite, retorna False
    assert correct_bracketing('(()') == False


def test_c21_r1():
    # [R1/normal] Muitos fechamentos após abertura balanceada '(()))' , retorna False
    assert correct_bracketing('(()))') == False


def test_c22_r1():
    # [R1/normal] Sequência longa de aberturas seguida de igual número de fechamentos '((((((()))))))' , retorna True
    assert correct_bracketing('((((((()))))))') == True


def test_c23_r1():
    # [R1/normal] Entrada com um fechamento extra no meio '(()))(' , retorna False
    assert correct_bracketing('(()))(') == False
