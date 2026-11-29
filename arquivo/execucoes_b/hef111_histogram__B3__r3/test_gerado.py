"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef111_histogram."""

import math

import pytest

from alvo import histogram


def test_c1_r1():
    # [R1/normal] Todas as letras aparecem uma vez; todas devem ser retornadas com contagem 1
    r = histogram('a b c')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 1, 'b': 1, 'c': 1}


def test_c2_r1():
    # [R1/normal] Duas letras empatadas com 2 ocorrências cada
    r = histogram('a b b a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2, 'b': 2}


def test_c3_r1():
    # [R1/normal] Empate entre a e b com 2 ocorrências, c com 1 deve ficar de fora
    r = histogram('a b c a b')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2, 'b': 2}


def test_c4_r1():
    # [R1/normal] Uma única letra com maioria absoluta
    r = histogram('b b b b a')
    assert type(r).__name__ == 'dict'
    assert r == {'b': 4}


def test_c5_r1():
    # [R1/fronteira] String vazia deve retornar dicionário vazio
    r = histogram('')
    assert type(r).__name__ == 'dict'
    assert r == {}


def test_c6_r1():
    # [R1/fronteira] Uma única letra sem espaços
    r = histogram('a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 1}


def test_c7_r1():
    # [R1/fronteira] Uma única letra repetida várias vezes
    r = histogram('z z z')
    assert type(r).__name__ == 'dict'
    assert r == {'z': 3}


def test_c8_r1():
    # [R1/normal] Três letras empatadas com o máximo de ocorrências
    r = histogram('x y z x y z')
    assert type(r).__name__ == 'dict'
    assert r == {'x': 2, 'y': 2, 'z': 2}


def test_c9_r1():
    # [R1/normal] Letra máxima aparece no início e no fim da sequência
    r = histogram('a c b a d a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 3}


def test_c10_r1():
    # [R1/normal] Letra máxima no meio com contagem superior às demais
    r = histogram('c d e e e d')
    assert type(r).__name__ == 'dict'
    assert r == {'e': 3}


def test_c11_r1():
    # [R1/fronteira] Duas letras diferentes, ambas com ocorrência única
    r = histogram('m n')
    assert type(r).__name__ == 'dict'
    assert r == {'m': 1, 'n': 1}


def test_c12_r1():
    # [R1/fronteira] Duas letras iguais, sem espaço entre repetições
    r = histogram('q q')
    assert type(r).__name__ == 'dict'
    assert r == {'q': 2}


def test_c13_r1():
    # [R1/normal] Muitas letras distintas com um único vencedor com 3 ocorrências
    r = histogram('a b c d e f g a a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 3}


def test_c14_r1():
    # [R1/normal] Duas letras com 3 ocorrências e uma com 2 ocorrências
    r = histogram('a a a b b b c c')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 3, 'b': 3}


def test_c15_r1():
    # [R1/fronteira] Espaços múltiplos entre letras não devem alterar a contagem
    r = histogram('a  b   a')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2}


def test_c16_r1():
    # [R1/fronteira] Apenas espaços: nenhuma letra, retorno vazio
    r = histogram('   ')
    assert type(r).__name__ == 'dict'
    assert r == {}


def test_c17_r1():
    # [R1/normal] Letras repetidas em blocos consecutivos
    r = histogram('k k l l l')
    assert type(r).__name__ == 'dict'
    assert r == {'l': 3}


def test_c18_r1():
    # [R1/normal] Empate entre duas letras de contagem 4 com outras de contagem menor
    r = histogram('a a a a b b b b c')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 4, 'b': 4}


def test_c19_r1():
    # [R1/fronteira] Letra com contagem 2 vence letras com contagem 1
    r = histogram('a b a c d')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2}


def test_c20_r1():
    # [R1/normal] Vencedor único com contagem alta entre letras variadas
    r = histogram('p q r s p q p')
    assert type(r).__name__ == 'dict'
    assert r == {'p': 3}


def test_c21_r1():
    # [R1/fronteira] Entrada apenas com espaço à direita e à esquerda
    r = histogram(' a b a ')
    assert type(r).__name__ == 'dict'
    assert r == {'a': 2}


def test_c22_r1():
    # [R1/normal] Duas letras empatadas no topo em sequência longa com ruído
    r = histogram('e f g e f h g')
    assert type(r).__name__ == 'dict'
    assert r == {'e': 2, 'f': 2, 'g': 2}
