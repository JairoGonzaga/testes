"""Testes gerados pela condição B (agente) para hef054_same_chars."""

import math

import pytest

from alvo import same_chars


def test_c1_r1():
    # [R1/normal] Mesmos caracteres distintos em ordens e quantidades diferentes devem retornar True (exemplo 1 da docstring)
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True


def test_c2_r1():
    # [R1/normal] Segunda palavra contém apenas os caracteres da primeira, com repetições (exemplo 2 da docstring)
    assert same_chars('abcd', 'dddddddabc') == True


def test_c3_r1():
    # [R1/normal] A relação é simétrica: a ordem dos argumentos não altera o resultado (exemplo 3 da docstring)
    assert same_chars('dddddddabc', 'abcd') == True


def test_c4_r1():
    # [R1/normal] Palavra com caractere 'e' ausente na segunda deve retornar False (exemplo 4 da docstring)
    assert same_chars('eabcd', 'dddddddabc') == False


def test_c5_r1():
    # [R1/normal] Segunda palavra com caractere 'e' extra que não existe na primeira deve retornar False (exemplo 5 da docstring)
    assert same_chars('abcd', 'dddddddabce') == False


def test_c6_r1():
    # [R1/normal] Conjuntos de caracteres iguais mas com a segunda palavra exigindo quantidades diferentes de 'd' e 'z' devem resultar em False (exemplo 6 da docstring)
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') == False


def test_c7_r1():
    # [R1/fronteira] Duas strings vazias possuem o mesmo conjunto de caracteres (vazio) e devem retornar True
    assert same_chars('', '') == True


def test_c8_r1():
    # [R1/fronteira] Uma string vazia contra uma não vazia não possui os mesmos caracteres e deve retornar False
    assert same_chars('', 'abc') == False


def test_c9_r1():
    # [R1/fronteira] Uma string não vazia contra uma vazia deve retornar False (simetria da fronteira)
    assert same_chars('abc', '') == False


def test_c10_r1():
    # [R1/fronteira] Strings de um único caractere idêntico devem retornar True
    assert same_chars('a', 'a') == True


def test_c11_r1():
    # [R1/fronteira] Caracteres únicos diferentes devem retornar False
    assert same_chars('a', 'b') == False
