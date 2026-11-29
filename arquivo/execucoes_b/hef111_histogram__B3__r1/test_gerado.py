"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef111_histogram."""

import math

import pytest

from alvo import histogram


def test_c1_r1():
    # [R1/normal] Todas as letras aparecem uma única vez: todas devem ser retornadas com contagem 1
    r = histogram('a b c')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 1, 'b': 1, 'c': 1}


def test_c2_r1():
    # [R1/normal] Duas letras empatadas com a maior frequência (2) devem ser ambas retornadas
    r = histogram('a b b a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2, 'b': 2}


def test_c3_r1():
    # [R1/normal] Duas letras empatadas com frequência 2, com uma letra menos frequente intercalada, que deve ser excluída
    r = histogram('a b c a b')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2, 'b': 2}


def test_c4_r1():
    # [R1/normal] Uma única letra com a maior frequência absoluta
    r = histogram('b b b b a')
    assert type(r).__name__ == 'dict'
    assert r == {'b': 4}


def test_c5_r1():
    # [R1/fronteira] String vazia deve retornar dicionário vazio
    r = histogram('')
    assert type(r).__name__ == 'dict'
    assert r == {}


def test_c6_r1():
    # [R1/fronteira] Uma única letra isolada
    r = histogram('a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 1}


def test_c7_r1():
    # [R1/fronteira] Uma única letra repetida várias vezes
    r = histogram('a a a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 3}


def test_c8_r1():
    # [R1/fronteira] Duas ocorrências da mesma letra; contagem mínima para repetição
    r = histogram('a a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2}


def test_c9_r1():
    # [R1/fronteira] Três letras empatadas com frequência máxima 2 e uma letra com frequência 1
    r = histogram('a a b b c c d')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2, 'b': 2, 'c': 2}


def test_c10_r1():
    # [R1/fronteira] Empate entre letras com frequência 1 quando todas são distintas com uma única repetição
    r = histogram('x y x')
    assert type(r).__name__ == 'dict'
    assert r == {'x': 2}


def test_c11_r1():
    # [R1/normal] Letra máxima aparece no início, meio e fim da sequência
    r = histogram('q z q w q')
    assert type(r).__name__ == 'dict'
    assert r == {'q': 3}


def test_c12_r1():
    # [R1/normal] Letras empatadas com frequência 3 entre letras de frequência menor
    r = histogram('a a a b b c c c d')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 3, 'c': 3}


def test_c13_r1():
    # [R1/normal] Todas as letras do alfabeto menor com frequência igual a 1
    r = histogram('a b c d e f g')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 1, 'b': 1, 'c': 1, 'd': 1, 'e': 1, 'f': 1, 'g': 1}


def test_c14_r1():
    # [R1/normal] Letra máxima única com frequência maior que as demais
    r = histogram('a b a c a b')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 3}


def test_c15_r1():
    # [R1/normal] Três letras empatadas com a frequência máxima de 2
    r = histogram('a b c a b c')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2, 'b': 2, 'c': 2}


def test_c16_r1():
    # [R1/fronteira] Espaçamento simples: entrada com um espaço entre letras de frequência 1 cada
    r = histogram('m n')
    assert type(r).__name__ == 'dict'
    assert r == {'m': 1, 'n': 1}


def test_c17_r1():
    # [R1/normal] Letras repetidas consecutivamente em blocos com empate entre dois grupos
    r = histogram('h h e e l l')
    assert type(r).__name__ == 'dict'
    assert r == {'h': 2, 'e': 2, 'l': 2}


def test_c18_r1():
    # [R1/normal] Maior frequência de 4 compartilhada por duas letras
    r = histogram('a a a a b b b b c')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 4, 'b': 4}


def test_c19_r1():
    # [R1/normal] Letra com frequência 5 vence letras com frequência 2 e 1
    r = histogram('k k k k k m m n')
    assert type(r).__name__ == 'dict'
    assert r == {'k': 5}


def test_c20_r1():
    # [R1/invalida] Entrada None: regras não definem o comportamento; teste de robustez a tipo não suportado
    r = histogram(None)
    assert type(r).__name__ == 'dict'
    assert r == {}
