"""Testes gerados pela condição B (agente) para hef054_same_chars."""

import math

import pytest

from alvo import same_chars


def test_c1_r1():
    # [R1/normal] Palavras com mesmo conjunto de caracteres (com repetições diferentes) devem retornar True, exemplo da docstring
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True


def test_c2_r1():
    # [R1/normal] s1 contém os mesmos caracteres de s0 com repetições extras, exemplo da docstring
    assert same_chars('abcd', 'dddddddabc') == True


def test_c3_r1():
    # [R1/normal] Simetria: a ordem dos argumentos não altera o resultado quando os conjuntos são iguais
    assert same_chars('dddddddabc', 'abcd') == True


def test_c4_r1():
    # [R1/normal] s0 possui caractere 'e' ausente em s1, conjuntos diferentes deve retornar False
    assert same_chars('eabcd', 'dddddddabc') == False


def test_c5_r1():
    # [R1/normal] s1 possui caractere 'e' ausente em s0, conjuntos diferentes deve retornar False
    assert same_chars('abcd', 'dddddddabce') == False


def test_c6_r1():
    # [R1/normal] Mesmo conjunto de caracteres porém com 'e' em posição diferente e contagem de 'd' distinta; exemplo da docstring com resultado False
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') == False


def test_c7_r1():
    # [R1/fronteira] Duas strings vazias possuem o mesmo conjunto (vazio) de caracteres
    assert same_chars('', '') == True


def test_c8_r1():
    # [R1/fronteira] Uma string vazia e outra não vazia não possuem o mesmo conjunto de caracteres
    assert same_chars('', 'abc') == False


def test_c9_r1():
    # [R1/fronteira] Strings idênticas com um único caractere
    assert same_chars('a', 'a') == True


def test_c10_r1():
    # [R1/fronteira] Caracteres únicos diferentes
    assert same_chars('a', 'b') == False
