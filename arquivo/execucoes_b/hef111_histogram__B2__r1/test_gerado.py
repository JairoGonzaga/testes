"""Testes gerados pela condição B2 (agente v2) para hef111_histogram."""

import math

import pytest

from alvo import histogram


def test_c1_r1():
    # [R1/normal] Letras todas distintas: todas devolvidas com contagem 1
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_c2_r1():
    # [R1/normal] Empate entre duas letras com maior repetição, ambas devolvidas
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_c3_r1():
    # [R1/normal] Duas letras empatadas no máximo, a terceira com menos ocorrências é excluída
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_c4_r1():
    # [R1/normal] Uma única letra dominante devolvida com sua contagem
    assert histogram('b b b b a') == {'b': 4}


def test_c5_r1():
    # [R1/fronteira] String vazia retorna dicionário vazio
    assert histogram('') == {}


def test_c6_r1():
    # [R1/fronteira] Uma única letra com uma ocorrência
    assert histogram('a') == {'a': 1}


def test_c7_r1():
    # [R1/fronteira] Uma única letra repetida várias vezes
    assert histogram('z z z z z z z') == {'z': 7}


def test_c8_r1():
    # [R1/normal] Três letras empatadas no máximo, todas devolvidas
    assert histogram('a b c a b c') == {'a': 2, 'b': 2, 'c': 2}


def test_c9_r1():
    # [R1/normal] Letra máxima aparece no meio da sequência, demais menores excluídas
    assert histogram('x y x z x y') == {'x': 3}


def test_c10_r1():
    # [R1/normal] Letra com maior contagem no fim da sequência
    assert histogram('a b a b c c c') == {'c': 3}


def test_c11_r1():
    # [R1/normal] Duas letras com contagem 2 e uma com 1: apenas as de contagem máxima
    assert histogram('q w q w e') == {'q': 2, 'w': 2}


def test_c12_r1():
    # [R1/normal] Letras espaçadas por múltiplos espaços ainda contam corretamente
    assert histogram('a  a   b') == {'a': 2}


def test_c13_r1():
    # [R1/normal] Letra com contagem maior que todas as demais, em sequência longa
    assert histogram('a b c d e f g h a a a a a') == {'a': 6}


def test_c14_r1():
    # [R1/normal] Duas letras empatadas com contagem 3 entre várias outras
    assert histogram('m n m n m n o p o') == {'m': 3, 'n': 3}


def test_c15_r1():
    # [R1/fronteira] Todas as letras do alfabeto uma vez cada
    assert histogram('a b c d e f g h i j k l m n o p q r s t u v w x y z') == {'a': 1, 'b': 1, 'c': 1, 'd': 1, 'e': 1, 'f': 1, 'g': 1, 'h': 1, 'i': 1, 'j': 1, 'k': 1, 'l': 1, 'm': 1, 'n': 1, 'o': 1, 'p': 1, 'q': 1, 'r': 1, 's': 1, 't': 1, 'u': 1, 'v': 1, 'w': 1, 'x': 1, 'y': 1, 'z': 1}


def test_c16_r1():
    # [R1/fronteira] Empate entre a menor e a maior letra do alfabeto
    assert histogram('a z z a') == {'a': 2, 'z': 2}


def test_c17_r1():
    # [R1/fronteira] Dois empates de contagem 1 em dois cenários distintos: string de duas letras iguais
    assert histogram('k k') == {'k': 2}


def test_c18_r1():
    # [R1/normal] Diferença de contagem de um unitário: 2 vs 1 retorna apenas a de 2
    assert histogram('a a b') == {'a': 2}


def test_c19_r1():
    # [R1/normal] Diferença de contagem de um unitário: empate em 1 com todas as letras distintas, mesmo com a repetida ausente
    assert histogram('p q r s') == {'p': 1, 'q': 1, 'r': 1, 's': 1}


def test_c20_r1():
    # [R1/normal] Sequência com alternância perfeita e empate de todas as letras
    assert histogram('a b a b a b') == {'a': 3, 'b': 3}


def test_c21_r1():
    # [R1/normal] Letra dominante com contagem alta em sequência com muitas outras letras
    assert histogram('d e f d g h d i j d') == {'d': 4}


def test_c22_r1():
    # [R1/invalida] Entrada não-string (None) não é um texto válido de letras separadas por espaço
    with pytest.raises(TypeError):
        histogram(None)
