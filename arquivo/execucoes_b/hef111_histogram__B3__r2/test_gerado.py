"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef111_histogram."""

import math

import pytest

from alvo import histogram


def test_c1_r1():
    # [R1/normal] Letras todas distintas, cada uma com contagem 1 (retorna todas)
    r = histogram('a b c')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 1, 'b': 1, 'c': 1}


def test_c2_r1():
    # [R1/normal] Duas letras empatadas no máximo (a e b com 2)
    r = histogram('a b b a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2, 'b': 2}


def test_c3_r1():
    # [R1/normal] Empate entre a e b com 2 ocorrências, c com 1 deve ser excluída
    r = histogram('a b c a b')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2, 'b': 2}


def test_c4_r1():
    # [R1/normal] Uma única letra com máximo absoluto (b com 4)
    r = histogram('b b b b a')
    assert type(r).__name__ == 'dict'
    assert r == {'b': 4}


def test_c5_r1():
    # [R1/fronteira] String vazia retorna dicionário vazio
    r = histogram('')
    assert type(r).__name__ == 'dict'
    assert r == {}


def test_c6_r1():
    # [R1/fronteira] Única letra, uma ocorrência
    r = histogram('a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 1}


def test_c7_r1():
    # [R1/fronteira] Única letra repetida duas vezes
    r = histogram('a a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2}


def test_c8_r1():
    # [R1/normal] Três letras empatadas com o mesmo número de ocorrências (2 cada)
    r = histogram('a b c a b c')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2, 'b': 2, 'c': 2}


def test_c9_r1():
    # [R1/normal] Máximo único em letra não alfabeticamente inicial (c com 3)
    r = histogram('a b c c c')
    assert type(r).__name__ == 'dict'
    assert r == {'c': 3}


def test_c10_r1():
    # [R1/normal] Letra com maior contagem aparece no meio da string
    r = histogram('x y z y a')
    assert type(r).__name__ == 'dict'
    assert r == {'y': 2}


def test_c11_r1():
    # [R1/fronteira] Duas letras com 1 ocorrência cada, ambas retornadas
    r = histogram('m n')
    assert type(r).__name__ == 'dict'
    assert r == {'m': 1, 'n': 1}


def test_c12_r1():
    # [R1/fronteira] Diferença de contagem de 1 (a com 2, b com 1) retorna só a
    r = histogram('a a b')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2}


def test_c13_r1():
    # [R1/normal] Muitas ocorrências de uma letra e poucas de outras
    r = histogram('q q q q q r s')
    assert type(r).__name__ == 'dict'
    assert r == {'q': 5}


def test_c14_r1():
    # [R1/normal] Todas as letras do conjunto empatadas (quatro letras com 2)
    r = histogram('a b c d a b c d')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2, 'b': 2, 'c': 2, 'd': 2}


def test_c15_r1():
    # [R1/fronteira] Letras com contagem 3 empatadas e uma com 2 excluída
    r = histogram('a a a b b b c c')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 3, 'b': 3}


def test_c16_r1():
    # [R1/normal] Letra repetida consecutivamente várias vezes sem outras letras
    r = histogram('z z z')
    assert type(r).__name__ == 'dict'
    assert r == {'z': 3}


def test_c17_r1():
    # [R1/normal] Duas letras empatadas no topo com contagem 3 e uma com contagem menor
    r = histogram('k l k l k l m')
    assert type(r).__name__ == 'dict'
    assert r == {'k': 3, 'l': 3}


def test_c18_r1():
    # [R1/fronteira] Letra máxima é a última da ordem alfabética (z com 2)
    r = histogram('a z z')
    assert type(r).__name__ == 'dict'
    assert r == {'z': 2}


def test_c19_r1():
    # [R1/normal] Letras de início e fim do alfabeto empatadas no máximo
    r = histogram('a z a z b')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2, 'z': 2}


def test_c20_r1():
    # [R1/normal] Sequência longa mista com máximo único (e com 4)
    r = histogram('e f e g e h e')
    assert type(r).__name__ == 'dict'
    assert r == {'e': 4}


def test_c21_r1():
    # [R1/normal] Espaço extra entre letras não altera a contagem (a com 2 e b com 2)
    r = histogram('a  b   a b')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2, 'b': 2}


def test_c22_r1():
    # [R1/invalida] Letras maiúsculas fora do domínio (lowercase) — entrada inválida
    r = histogram('A B A')
    assert type(r).__name__ == 'dict'
    assert r == {'A': 2}


def test_c23_r1():
    # [R1/invalida] Caractere não-letra fora do domínio (dígito)
    r = histogram('a 1 a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2}
