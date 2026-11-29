"""Testes gerados pela condição B (agente) para hef111_histogram."""

import math

import pytest

from alvo import histogram


def test_c1_r1():
    # [R1/normal] Letras todas distintas, cada uma com contagem 1; devem aparecer todas no resultado
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_c2_r1():
    # [R1/normal] Duas letras empatadas com a maior contagem (2); ambas devem ser retornadas
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_c3_r1():
    # [R1/normal] Empate entre as letras de maior frequência, ignorando letra de frequência menor
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_c4_r1():
    # [R1/normal] Uma única letra com maior contagem; retorna apenas ela
    assert histogram('b b b b a') == {'b': 4}


def test_c5_r1():
    # [R1/fronteira] String vazia não contém letras; retorna dicionário vazio
    assert histogram('') == {}


def test_c6_r1():
    # [R1/fronteira] Única letra apenas uma vez; retorna essa letra com contagem 1
    assert histogram('a') == {'a': 1}


def test_c7_r1():
    # [R1/fronteira] Única letra repetida várias vezes; retorna a letra com a contagem total
    assert histogram('z z z z z z z z') == {'z': 8}


def test_c8_r1():
    # [R1/normal] Três letras empatadas com a maior contagem; todas devem ser retornadas
    assert histogram('a b c a b c d') == {'a': 2, 'b': 2, 'c': 2}
