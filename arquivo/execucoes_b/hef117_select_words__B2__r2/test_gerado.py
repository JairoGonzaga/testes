"""Testes gerados pela condição B2 (agente v2) para hef117_select_words."""

import math

import pytest

from alvo import select_words


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: palavras com exatamente 4 consoantes em 'Mary had a little lamb' retorna apenas 'little'
    assert select_words('Mary had a little lamb', 4) == ['little']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: palavras com exatamente 3 consoantes em 'Mary had a little lamb' retorna 'Mary' e 'lamb' na ordem de aparição
    assert select_words('Mary had a little lamb', 3) == ['Mary', 'lamb']


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma palavra de 'simple white space' tem exatamente 2 consoantes, retorna lista vazia
    assert select_words('simple white space', 2) == []


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'Hello world' com 4 consoantes retorna ['world']
    assert select_words('Hello world', 4) == ['world']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 'Uncle sam' com 3 consoantes retorna ['Uncle']
    assert select_words('Uncle sam', 3) == ['Uncle']


def test_c6_r1():
    # [R1/normal] String vazia deve retornar lista vazia, independentemente de n
    assert select_words('', 2) == []


def test_c7_r1():
    # [R1/fronteira] Com n=0, palavras sem consoantes (apenas vogais) devem ser selecionadas
    assert select_words('aei ou bca', 0) == ['aei', 'ou']


def test_c8_r1():
    # [R1/fronteira] Com n=0 e string com apenas consoantes, nenhuma palavra é selecionada
    assert select_words('bcd fgh', 0) == []


def test_c9_r1():
    # [R1/normal] Palavra com exatamente n consoantes é incluída (limite inferior de contagem atingido)
    assert select_words('strong', 3) == ['strong']


def test_c10_r1():
    # [R1/fronteira] Palavra com n-1 consoantes não é incluída (um abaixo do alvo)
    assert select_words('strong', 4) == []


def test_c11_r1():
    # [R1/fronteira] Palavra com n+1 consoantes não é incluída (um acima do alvo)
    assert select_words('strong', 2) == []


def test_c12_r1():
    # [R1/normal] Vogais maiúsculas e minúsculas não são consoantes: 'AEIOU' tem 0 consoantes
    assert select_words('AEIOU', 0) == ['AEIOU']


def test_c13_r1():
    # [R1/normal] Consoantes maiúsculas são contadas como consoantes: 'BCD' tem 3 consoantes
    assert select_words('BCD', 3) == ['BCD']


def test_c14_r1():
    # [R1/normal] Mistura de maiúsculas e minúsculas na contagem de consoantes de 'Hello' (H,l,l = 3)
    assert select_words('Hello', 3) == ['Hello']


def test_c15_r1():
    # [R1/normal] A ordem de aparição das palavras selecionadas é preservada
    assert select_words('bcd xyz abc qrs', 3) == ['bcd', 'xyz', 'qrs']


def test_c16_r1():
    # [R1/normal] Uma única palavra que atende ao critério é retornada em lista unitária
    assert select_words('world', 4) == ['world']


def test_c17_r1():
    # [R1/normal] Uma única palavra que não atende ao critério resulta em lista vazia
    assert select_words('world', 2) == []


def test_c18_r1():
    # [R1/normal] Palavras repetidas que atendem ao critério são todas incluídas, na ordem
    assert select_words('lamb lamb', 3) == ['lamb', 'lamb']


def test_c19_r1():
    # [R1/normal] Espaços múltiplos entre palavras não geram palavras vazias na saída
    assert select_words('Mary   lamb', 3) == ['Mary', 'lamb']


def test_c20_r1():
    # [R1/normal] Nenhuma palavra atende ao critério em string não vazia retorna lista vazia
    assert select_words('aeiou aeiou', 5) == []


def test_c21_r1():
    # [R1/normal] Todas as palavras atendem ao critério, todas são retornadas
    assert select_words('bc df gh', 2) == ['bc', 'df', 'gh']
