"""Testes gerados pela condição B (agente) para hef061_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] Um único parêntese de abertura não tem fechamento correspondente, deve retornar False
    assert correct_bracketing('(') == False


def test_c2_r1():
    # [R1/normal] Par simples de parênteses bem formado, deve retornar True
    assert correct_bracketing('()') == True


def test_c3_r1():
    # [R1/normal] Parênteses aninhados e balanceados, deve retornar True
    assert correct_bracketing('(()())') == True


def test_c4_r1():
    # [R1/normal] Fechamento antes de abertura seguido de par válido, o primeiro ')' não tem correspondente, deve retornar False
    assert correct_bracketing(')(()') == False


def test_c5_r1():
    # [R1/fronteira] String vazia não possui nenhum colchete; cada abertura (inexistente) tem fechamento correspondente, deve retornar True
    assert correct_bracketing('') == True


def test_c6_r1():
    # [R1/fronteira] Único parêntese de fechamento sem abertura, deve retornar False
    assert correct_bracketing(')') == False


def test_c7_r1():
    # [R1/normal] Dois pares em sequência, ambos balanceados, deve retornar True
    assert correct_bracketing('()()') == True


def test_c8_r1():
    # [R1/normal] Abertura extra sem fechamento ao final de sequência balanceada, deve retornar False
    assert correct_bracketing('(()') == False


def test_c9_r1():
    # [R1/normal] Fechamento extra ao final de sequência balanceada, deve retornar False
    assert correct_bracketing('())') == False


def test_c10_r1():
    # [R1/normal] Parênteses fechados na ordem invertida (')(' ), deve retornar False
    assert correct_bracketing(')(') == False
