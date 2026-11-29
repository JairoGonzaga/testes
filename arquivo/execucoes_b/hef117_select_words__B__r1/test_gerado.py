"""Testes gerados pela condição B (agente) para hef117_select_words."""

import math

import pytest

from alvo import select_words


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: apenas 'little' tem exatamente 4 consoantes em 'Mary had a little lamb'
    assert select_words('Mary had a little lamb', 4) == ['little']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'Mary' e 'lamb' têm 3 consoantes, na ordem em que aparecem na string
    assert select_words('Mary had a little lamb', 3) == ['Mary', 'lamb']


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma palavra de 'simple white space' tem exatamente 2 consoantes, retorna lista vazia
    assert select_words('simple white space', 2) == []


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'world' tem 4 consoantes em 'Hello world'
    assert select_words('Hello world', 4) == ['world']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 'Uncle' tem 3 consoantes em 'Uncle sam'
    assert select_words('Uncle sam', 3) == ['Uncle']


def test_c6_r1():
    # [R1/fronteira] String vazia deve retornar lista vazia
    assert select_words('', 2) == []


def test_c7_r1():
    # [R1/fronteira] n = 0: palavras sem nenhuma consoante (apenas vogais) devem ser selecionadas; 'a' e 'I' contam, 'Mary' não
    assert select_words('a e I Mary', 0) == ['a', 'e', 'I']


def test_c8_r1():
    # [R1/fronteira] Palavra de uma única consoante com n = 1 é selecionada
    assert select_words('b', 1) == ['b']


def test_c9_r1():
    # [R1/fronteira] n maior que o número de letras de qualquer palavra resulta em lista vazia
    assert select_words('abc de', 10) == []


def test_c10_r1():
    # [R1/normal] Maiúsculas e minúsculas contam igualmente como consoantes; 'BCD' e 'bcd' têm 3 consoantes cada
    assert select_words('BCD bcd', 3) == ['BCD', 'bcd']


def test_c11_r1():
    # [R1/normal] Vogais maiúsculas e minúsculas (A, E, I, O, U) não são consoantes: 'AEIOU' tem 0 consoantes
    assert select_words('AEIOU', 0) == ['AEIOU']


def test_c12_r1():
    # [R1/normal] Preserva a ordem de aparecimento das palavras na string
    assert select_words('bcd fgh jkl', 3) == ['bcd', 'fgh', 'jkl']


def test_c13_r1():
    # [R1/normal] Palavras são separadas por espaços; a palavra selecionada retorna sem alteração de capitalização
    assert select_words('Strength', 5) == ['Strength']
