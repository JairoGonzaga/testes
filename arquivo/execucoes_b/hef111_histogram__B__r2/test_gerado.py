"""Testes gerados pela condição B (agente) para hef111_histogram."""

import math

import pytest

from alvo import histogram


def test_c1_r1():
    # [R1/normal] Letras todas com a mesma frequência (1 cada) devem ser todas retornadas
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_c2_r1():
    # [R1/normal] Empate entre duas letras com a maior frequência (2) — ambas devem ser retornadas
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_c3_r1():
    # [R1/normal] Empate na frequência máxima entre duas letras, ignorando letra de menor frequência
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_c4_r1():
    # [R1/normal] Uma única letra com frequência máxima estritamente maior que as demais
    assert histogram('b b b b a') == {'b': 4}


def test_c5_r1():
    # [R1/fronteira] String vazia deve retornar dicionário vazio
    assert histogram('') == {}


def test_c6_r1():
    # [R1/fronteira] Uma única letra na entrada deve retornar essa letra com contagem 1
    assert histogram('a') == {'a': 1}


def test_c7_r1():
    # [R1/fronteira] Uma única letra repetida várias vezes deve retornar essa letra com a contagem total
    assert histogram('a a a a a') == {'a': 5}


def test_c8_r1():
    # [R1/normal] Todas as letras do alfabeto com frequência 1 devem ser retornadas
    assert histogram('a b c d e f g h i j k l m n o p q r s t u v w x y z') == {'a': 1, 'b': 1, 'c': 1, 'd': 1, 'e': 1, 'f': 1, 'g': 1, 'h': 1, 'i': 1, 'j': 1, 'k': 1, 'l': 1, 'm': 1, 'n': 1, 'o': 1, 'p': 1, 'q': 1, 'r': 1, 's': 1, 't': 1, 'u': 1, 'v': 1, 'w': 1, 'x': 1, 'y': 1, 'z': 1}
