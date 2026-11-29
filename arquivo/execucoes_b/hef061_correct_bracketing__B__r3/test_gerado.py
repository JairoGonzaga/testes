"""Testes gerados pela condição B (agente) para hef061_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] Um único parêntese de abertura não tem fechamento correspondente, deve retornar False
    assert correct_bracketing('(') == False


def test_c2_r1():
    # [R1/normal] Par simples de parênteses bem balanceado, deve retornar True
    assert correct_bracketing('()') == True


def test_c3_r1():
    # [R1/normal] Parênteses aninhados e sequenciais bem balanceados, deve retornar True
    assert correct_bracketing('(()())') == True


def test_c4_r1():
    # [R1/normal] Fechamento antes da abertura torna a sequência inválida, deve retornar False
    assert correct_bracketing(')(()') == False


def test_c5_r1():
    # [R1/fronteira] String vazia não possui brackets abertos sem fechamento, deve retornar True
    assert correct_bracketing('') == True


def test_c6_r1():
    # [R1/fronteira] Um único parêntese de fechamento não tem abertura correspondente, deve retornar False
    assert correct_bracketing(')') == False


def test_c7_r1():
    # [R1/normal] Dois parênteses de abertura seguidos de dois de fechamento aninhados, deve retornar True
    assert correct_bracketing('(())') == True


def test_c8_r1():
    # [R1/normal] Sequência com abertura excedente no fim, deve retornar False
    assert correct_bracketing('(()') == False


def test_c9_r1():
    # [R1/normal] Sequência com fechamento excedente após balanceamento completo, deve retornar False
    assert correct_bracketing('())') == False


def test_c10_r1():
    # [R1/normal] Múltiplos pares sequenciais bem balanceados, deve retornar True
    assert correct_bracketing('()()()') == True
