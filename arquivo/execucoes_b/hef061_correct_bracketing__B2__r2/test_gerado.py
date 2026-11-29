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
    # [R1/normal] Fechamento antes de abertura (')(' ) torna a sequência inválida, retorna False
    assert correct_bracketing(')(') == False


def test_c5_r1():
    # [R1/normal] Sequência começando com fechamento seguida de par válido retorna False
    assert correct_bracketing(')(()') == False


def test_c6_r1():
    # [R1/fronteira] String vazia não tem nenhum parêntese, logo todo aberto (zero) tem fechamento correspondente, retorna True
    assert correct_bracketing('') == True


def test_c7_r1():
    # [R1/fronteira] Único parêntese de fechamento não tem abertura correspondente, retorna False
    assert correct_bracketing(')') == False


def test_c8_r1():
    # [R1/normal] Dois pares sequenciais independentes retornam True
    assert correct_bracketing('()()') == True


def test_c9_r1():
    # [R1/normal] Dois parênteses de abertura seguidos de um fechamento deixam um aberto sem correspondente, retorna False
    assert correct_bracketing('(()') == False


def test_c10_r1():
    # [R1/normal] Dois parênteses de fechamento seguidos de uma abertura não balanceiam, retorna False
    assert correct_bracketing('())(') == False


def test_c11_r1():
    # [R1/normal] Aninhamento profundo e balanceado retorna True
    assert correct_bracketing('((()))') == True


def test_c12_r1():
    # [R1/normal] Aninhamento profundo com um fechamento a mais retorna False
    assert correct_bracketing('((())))') == False


def test_c13_r1():
    # [R1/normal] Aninhamento profundo com um aberto a mais retorna False
    assert correct_bracketing('(((()))') == False


def test_c14_r1():
    # [R1/normal] Várias sequências balanceadas em sequência retornam True
    assert correct_bracketing('(())()(())') == True


def test_c15_r1():
    # [R1/normal] Fechamento inicial inválido seguido de sequência balanceada retorna False
    assert correct_bracketing('()))((') == False


def test_c16_r1():
    # [R1/fronteira] Par de fechamento seguido de abertura e um fechamento fica desbalanceado, retorna False
    assert correct_bracketing(')()') == False


def test_c17_r1():
    # [R1/fronteira] Abertura seguida de fechamento e outro fechamento sobrando retorna False
    assert correct_bracketing('())') == False


def test_c18_r1():
    # [R1/normal] Único par aninhado dentro de outro par retorna True
    assert correct_bracketing('(())') == True


def test_c19_r1():
    # [R1/normal] Três aberturas e dois fechamentos deixam um aberto sem correspondente, retorna False
    assert correct_bracketing('((()') == False


def test_c20_r1():
    # [R1/normal] Par balanceado seguido de fechamento isolado retorna False
    assert correct_bracketing('()))') == False


def test_c21_r1():
    # [R1/normal] Sequência longa de pares balanceados retorna True
    assert correct_bracketing('()()()()()()()()()()') == True
