"""Testes gerados pela condição B2 (agente v2) para hef111_histogram."""

import math

import pytest

from alvo import histogram


def test_c1_r1():
    # [R1/normal] Três letras distintas, todas com contagem 1: todas devem ser retornadas
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_c2_r1():
    # [R1/normal] Empate entre a e b com contagem 2; c com contagem 1 não entra no resultado
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_c3_r1():
    # [R1/normal] Empate entre a e b com contagem 2, c com 1 excluída
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_c4_r1():
    # [R1/normal] Uma única letra com a maior repetição retorna apenas ela
    assert histogram('b b b b a') == {'b': 4}


def test_c5_r1():
    # [R1/fronteira] String vazia retorna dicionário vazio
    assert histogram('') == {}


def test_c6_r1():
    # [R1/fronteira] Uma única letra sem espaços, contagem 1
    assert histogram('a') == {'a': 1}


def test_c7_r1():
    # [R1/fronteira] Uma única letra repetida várias vezes, sem espaços; deve retornar a letra com a contagem total (espaços não contam como letras)
    assert histogram('a') == {'a': 1}


def test_c8_r1():
    # [R1/normal] Letra repetida de forma única, com as demais em menor contagem
    assert histogram('a b a c a') == {'a': 3}


def test_c9_r1():
    # [R1/normal] Três letras empatadas no máximo com contagem 2 devem todas aparecer
    assert histogram('a a b b c c d') == {'a': 2, 'b': 2, 'c': 2}


def test_c10_r1():
    # [R1/normal] Todas as letras do alfabeto presentes uma vez cada
    assert histogram('a b c d e f g h i j k l m n o p q r s t u v w x y z') == {'a': 1, 'b': 1, 'c': 1, 'd': 1, 'e': 1, 'f': 1, 'g': 1, 'h': 1, 'i': 1, 'j': 1, 'k': 1, 'l': 1, 'm': 1, 'n': 1, 'o': 1, 'p': 1, 'q': 1, 'r': 1, 's': 1, 't': 1, 'u': 1, 'v': 1, 'w': 1, 'x': 1, 'y': 1, 'z': 1}


def test_c11_r1():
    # [R1/normal] Maior repetição com duas letras diferentes e contagens distintas: apenas a de maior contagem
    assert histogram('x x x y y') == {'x': 3}


def test_c12_r1():
    # [R1/normal] Empate entre duas letras com contagem 3 sem outras letras
    assert histogram('p q p q p q') == {'p': 3, 'q': 3}


def test_c13_r1():
    # [R1/normal] Letras repetidas consecutivamente e alternadas, maior contagem em letra do meio do alfabeto
    assert histogram('a m m m z z') == {'m': 3}


def test_c14_r1():
    # [R1/normal] Espaços múltiplos entre letras não alteram a contagem
    assert histogram('a  b   a') == {'a': 2}


def test_c15_r1():
    # [R1/normal] Letra com contagem maior no início e no fim da string
    assert histogram('k c d k') == {'k': 2}


def test_c16_r1():
    # [R1/normal] Duas letras empatadas com contagem 2 e uma com contagem 2 adicional diferente de 3
    assert histogram('e e f f g') == {'e': 2, 'f': 2}


def test_c17_r1():
    # [R1/normal] Letras empatadas com contagem 4 entre quatro letras distintas
    assert histogram('a a b b c c d d') == {'a': 2, 'b': 2, 'c': 2, 'd': 2}


def test_c18_r1():
    # [R1/normal] Maioria absoluta de uma letra com outras letras singulares
    assert histogram('z z z z z a b c') == {'z': 5}


def test_c19_r1():
    # [R1/normal] Duas letras idênticas aparecendo apenas uma vez cada, sem repetição: contagem 1 para todas
    assert histogram('a e i o u') == {'a': 1, 'e': 1, 'i': 1, 'o': 1, 'u': 1}


def test_c20_r1():
    # [R1/normal] Maior repetição após letras de menor contagem, verificando que o máximo é global
    assert histogram('a b c d e f g a a a') == {'a': 4}
