"""Testes gerados pela condição B2 (agente v2) para hef117_select_words."""

import math

import pytest

from alvo import select_words


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: palavra 'little' tem 4 consoantes (l,t,l,t)
    assert select_words('Mary had a little lamb', 4) == ['little']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'Mary' e 'lamb' têm 3 consoantes, mantendo a ordem original
    assert select_words('Mary had a little lamb', 3) == ['Mary', 'lamb']


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma palavra com exatamente 2 consoantes resulta em lista vazia
    assert select_words('simple white space', 2) == []


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'world' tem 4 consoantes
    assert select_words('Hello world', 4) == ['world']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 'Uncle' tem 3 consoantes (n,c,l); 'sam' também tem 2 (s,m) e não entra
    assert select_words('Uncle sam', 3) == ['Uncle']


def test_c6_r1():
    # [R1/normal] String vazia deve retornar lista vazia
    assert select_words('', 3) == []


def test_c7_r1():
    # [R1/normal] Palavra composta apenas de vogais tem 0 consoantes e deve ser selecionada com n=0
    assert select_words('aeiou', 0) == ['aeiou']


def test_c8_r1():
    # [R1/normal] Palavra composta apenas de vogais não deve ser selecionada com n=1
    assert select_words('aeiou', 1) == []


def test_c9_r1():
    # [R1/normal] Maiúsculas e minúsculas contam igualmente como consoantes ('BCD' tem 3)
    assert select_words('BCD xyz', 3) == ['BCD', 'xyz']


def test_c10_r1():
    # [R1/normal] Vogais maiúsculas não contam como consoantes: 'AEI' tem 0
    assert select_words('AEI bcd', 0) == ['AEI']


def test_c11_r1():
    # [R1/normal] Palavra de uma única letra consoante tem 1 consoante
    assert select_words('b', 1) == ['b']


def test_c12_r1():
    # [R1/normal] Palavra de uma única vogal não tem consoantes e não é selecionada com n=1
    assert select_words('a', 1) == []


def test_c13_r1():
    # [R1/normal] Todas as palavras da string atendem ao critério e a ordem original é preservada
    assert select_words('bcd fgh jkl', 3) == ['bcd', 'fgh', 'jkl']


def test_c14_r1():
    # [R1/normal] Nenhuma palavra atende ao critério resultando em lista vazia
    assert select_words('ab ea ou', 5) == []


def test_c15_r1():
    # [R1/normal] Palavra com muitas consoantes sendo selecionada corretamente com n alto
    assert select_words('strengths ab', 6) == ['strengths']


def test_c16_r1():
    # [R1/fronteira] Limite inferior: n=0 com string vazia retorna lista vazia
    assert select_words('', 0) == []


def test_c17_r1():
    # [R1/fronteira] Limite inferior: n=0 com palavras que possuem consoantes não seleciona nenhuma
    assert select_words('bcd fgh', 0) == []


def test_c18_r1():
    # [R1/fronteira] Fronteira: palavra com exatamente n consoantes é incluída (n=3 em 'bcd')
    assert select_words('bcd', 3) == ['bcd']


def test_c19_r1():
    # [R1/fronteira] Fronteira: palavra com n-1 consoantes não é incluída (n=3 em 'bc')
    assert select_words('bc', 3) == []


def test_c20_r1():
    # [R1/fronteira] Fronteira: palavra com n+1 consoantes não é incluída (n=3 em 'bcdf')
    assert select_words('bcdf', 3) == []


def test_c21_r1():
    # [R1/fronteira] n maior que o número de letras de qualquer palavra resulta em lista vazia
    assert select_words('abc def', 100) == []


def test_c22_r1():
    # [R1/normal] Múltiplos espaços entre palavras são tratados sem gerar palavras vazias
    assert select_words('bcd   fgh', 3) == ['bcd', 'fgh']
