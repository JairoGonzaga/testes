"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef117_select_words."""

import math

import pytest

from alvo import select_words


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: apenas 'little' tem exatamente 4 consoantes
    r = select_words('Mary had a little lamb', 4)
    assert type(r).__name__ == 'list'
    assert r == ['little']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'Mary' e 'lamb' têm 3 consoantes, na ordem original
    r = select_words('Mary had a little lamb', 3)
    assert type(r).__name__ == 'list'
    assert r == ['Mary', 'lamb']


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma palavra tem 2 consoantes, retorna lista vazia
    r = select_words('simple white space', 2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'world' tem 4 consoantes
    r = select_words('Hello world', 4)
    assert type(r).__name__ == 'list'
    assert r == ['world']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 'Uncle' tem 3 consoantes e 'sam' também, ambos devem aparecer
    r = select_words('Uncle sam', 3)
    assert type(r).__name__ == 'list'
    assert r == ['Uncle']


def test_c6_r1():
    # [R1/fronteira] String vazia deve retornar lista vazia
    r = select_words('', 2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/fronteira] n = 0: palavras só com vogais devem ser selecionadas
    r = select_words('aei oo bcd', 0)
    assert type(r).__name__ == 'list'
    assert r == ['aei', 'oo']


def test_c8_r1():
    # [R1/fronteira] n = 0 com string sem palavras sem consoantes, retorna lista vazia
    r = select_words('bcd fgh', 0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c9_r1():
    # [R1/fronteira] n = 1: uma palavra com exatamente 1 consoante
    r = select_words('a b cc', 1)
    assert type(r).__name__ == 'list'
    assert r == ['b']


def test_c10_r1():
    # [R1/fronteira] Palavra com exatamente n consoantes no limite inferior (n=1) e uma com 2 que não deve entrar
    r = select_words('ab bc', 1)
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c11_r1():
    # [R1/fronteira] Palavra com n-1 consoantes não deve ser incluída (n=3, palavra com 2)
    r = select_words('ab xyz', 3)
    assert type(r).__name__ == 'list'
    assert r == ['xyz']


def test_c12_r1():
    # [R1/fronteira] Palavra com n+1 consoantes não deve ser incluída (n=2, palavra com 3)
    r = select_words('bcd ab', 2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/normal] Maiúsculas e minúsculas devem contar igualmente como consoantes
    r = select_words('BCD bcd', 3)
    assert type(r).__name__ == 'list'
    assert r == ['BCD', 'bcd']


def test_c14_r1():
    # [R1/normal] Vogais maiúsculas não contam como consoantes
    r = select_words('AEI BCD', 3)
    assert type(r).__name__ == 'list'
    assert r == ['BCD']


def test_c15_r1():
    # [R1/normal] Ordem de aparecimento deve ser preservada
    r = select_words('bcd xyz qrs', 3)
    assert type(r).__name__ == 'list'
    assert r == ['bcd', 'xyz', 'qrs']


def test_c16_r1():
    # [R1/normal] Palavra repetida na string deve aparecer tantas vezes quantas ocorrer
    r = select_words('bcd bcd ax', 3)
    assert type(r).__name__ == 'list'
    assert r == ['bcd', 'bcd']


def test_c17_r1():
    # [R1/normal] Espaços múltiplos entre palavras não devem gerar palavras vazias
    r = select_words('bcd   xyz', 3)
    assert type(r).__name__ == 'list'
    assert r == ['bcd', 'xyz']


def test_c18_r1():
    # [R1/normal] String com apenas espaços deve retornar lista vazia
    r = select_words('   ', 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c19_r1():
    # [R1/normal] Palavra de uma única letra consoante com n=1
    r = select_words('b', 1)
    assert type(r).__name__ == 'list'
    assert r == ['b']


def test_c20_r1():
    # [R1/normal] Palavra de uma única vogal com n=0
    r = select_words('a', 0)
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c21_r1():
    # [R1/normal] Nenhuma palavra atinge n consoantes, mesmo com outras presentes
    r = select_words('ab cd ef', 5)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c22_r1():
    # [R1/normal] Todas as palavras têm exatamente n consoantes
    r = select_words('bcd fgh jkl', 3)
    assert type(r).__name__ == 'list'
    assert r == ['bcd', 'fgh', 'jkl']
