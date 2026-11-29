"""Testes gerados pela condição B (agente) para hef111_histogram."""

import math

import pytest

from alvo import histogram


def test_c1_r1():
    # [R1/normal] Letras todas distintas, cada uma com contagem 1; devem aparecer todas no resultado
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_c2_r1():
    # [R1/normal] Empate entre duas letras com a maior ocorrência; ambas devem ser retornadas
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_c3_r1():
    # [R1/normal] Empate entre letras de maior ocorrência, com outra letra de menor frequência excluída do resultado
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_c4_r1():
    # [R1/normal] Uma única letra com maior ocorrência estritamente superior às demais
    assert histogram('b b b b a') == {'b': 4}


def test_c5_r1():
    # [R1/fronteira] String vazia deve retornar dicionário vazio
    assert histogram('') == {}


def test_c6_r1():
    # [R1/fronteira] Uma única letra aparecendo uma vez
    assert histogram('a') == {'a': 1}


def test_c7_r1():
    # [R1/fronteira] Uma única letra repetida várias vezes deve retornar apenas ela com a contagem total
    assert histogram('z z z z z z z') == {'z': 7}


def test_c8_r1():
    # [R1/normal] Três letras empatadas com a maior ocorrência; todas devem ser retornadas, excluindo as de menor contagem
    assert histogram('x x y y z w w w') == {'w': 3}


def test_c9_r1():
    # [R1/normal] Três letras empatadas com a mesma maior ocorrência, com outra de contagem menor excluída
    assert histogram('a a b b c c d') == {'a': 2, 'b': 2, 'c': 2}
