"""Testes gerados pela condição B2 (agente v2) para hef111_histogram."""

import math

import pytest

from alvo import histogram


def test_c1_r1():
    # [R1/normal] Três letras distintas, todas com contagem 1: devolve todas
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_c2_r1():
    # [R1/normal] Empate entre a e b com contagem 2; c fica de fora por ter menos ocorrências
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_c3_r1():
    # [R1/normal] Empate entre a e b com contagem 2 numa sequência mista
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_c4_r1():
    # [R1/normal] Uma única letra com a maior contagem (4)
    assert histogram('b b b b a') == {'b': 4}


def test_c5_r1():
    # [R1/fronteira] Entrada vazia devolve dicionário vazio
    assert histogram('') == {}


def test_c6_r1():
    # [R1/fronteira] Uma única letra, contagem 1
    assert histogram('a') == {'a': 1}


def test_c7_r1():
    # [R1/fronteira] Uma única letra repetida várias vezes
    assert histogram('x x x x x') == {'x': 5}


def test_c8_r1():
    # [R1/normal] Letra com maior contagem no meio da sequência
    assert histogram('a c b c d c e') == {'c': 3}


def test_c9_r1():
    # [R1/normal] Três letras empatadas com a maior contagem (2)
    assert histogram('a b c a b c') == {'a': 2, 'b': 2, 'c': 2}


def test_c10_r1():
    # [R1/normal] Letras com contagens 1 e 2: apenas as de contagem 2 são devolvidas
    assert histogram('a b b c') == {'b': 2}


def test_c11_r1():
    # [R1/normal] Todas as letras do alfabeto aparecendo uma vez
    assert histogram('a b c d e f g h i j k l m n o p q r s t u v w x y z') == {'a': 1, 'b': 1, 'c': 1, 'd': 1, 'e': 1, 'f': 1, 'g': 1, 'h': 1, 'i': 1, 'j': 1, 'k': 1, 'l': 1, 'm': 1, 'n': 1, 'o': 1, 'p': 1, 'q': 1, 'r': 1, 's': 1, 't': 1, 'u': 1, 'v': 1, 'w': 1, 'x': 1, 'y': 1, 'z': 1}


def test_c12_r1():
    # [R1/normal] Maior contagem vence mesmo com letra de menor ordem alfabética repetida menos
    assert histogram('z z z a a') == {'z': 3}


def test_c13_r1():
    # [R1/normal] Empate entre duas letras com contagem 3 e outra com 2
    assert histogram('p p p q q q r r') == {'p': 3, 'q': 3}


def test_c14_r1():
    # [R1/normal] Letra repetida consecutivamente, seguida de outra com mesma contagem
    assert histogram('m m n n') == {'m': 2, 'n': 2}


def test_c15_r1():
    # [R1/normal] Letra aparecendo sozinha no início sem empate
    assert histogram('k a a a') == {'a': 3}


def test_c16_r1():
    # [R1/normal] Dois pares empatados com contagem 2 e uma letra com 1
    assert histogram('a a b b c') == {'a': 2, 'b': 2}


def test_c17_r1():
    # [R1/normal] Contagem grande de uma única letra
    assert histogram('a a a a a a a a a a') == {'a': 10}


def test_c18_r1():
    # [R1/normal] Empate entre letra de contagem 2 no início e outra no fim
    assert histogram('f g h i f g') == {'f': 2, 'g': 2}


def test_c19_r1():
    # [R1/fronteira] Duas letras iguais, contagem 2 sem empate
    assert histogram('a a') == {'a': 2}


def test_c20_r1():
    # [R1/fronteira] Duas letras distintas, ambas com contagem 1 (empate no mínimo)
    assert histogram('a b') == {'a': 1, 'b': 1}


def test_c21_r1():
    # [R1/normal] Letras com contagens 1, 2 e 3: só a de maior contagem
    assert histogram('a b b c c c') == {'c': 3}


def test_c22_r1():
    # [R1/normal] Entrada com letras de cada extremo do alfabeto empatadas
    assert histogram('a z a z') == {'a': 2, 'z': 2}
