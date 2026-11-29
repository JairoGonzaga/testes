"""Testes gerados pela condição B (agente) para hef054_same_chars."""

import math

import pytest

from alvo import same_chars


def test_c1_r1():
    # [R1/normal] Palavras com mesmo conjunto de caracteres (com repetições diferentes) devem retornar True, exemplo da docstring
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True


def test_c2_r1():
    # [R1/normal] Segunda palavra contém apenas os caracteres da primeira com repetições, deve retornar True
    assert same_chars('abcd', 'dddddddabc') == True


def test_c3_r1():
    # [R1/normal] A relação é simétrica: a ordem dos argumentos não altera o resultado (True)
    assert same_chars('dddddddabc', 'abcd') == True


def test_c4_r1():
    # [R1/normal] Primeira palavra tem caractere 'e' ausente na segunda, deve retornar False
    assert same_chars('eabcd', 'dddddddabc') == False


def test_c5_r1():
    # [R1/normal] Segunda palavra tem caractere 'e' extra ausente na primeira, deve retornar False
    assert same_chars('abcd', 'dddddddabce') == False


def test_c6_r1():
    # [R1/normal] Mesmos caracteres mas a segunda palavra possui 'e' ausente na primeira (conjuntos diferentes), deve retornar False
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') == False


def test_c7_r1():
    # [R1/fronteira] Ambas as strings vazias possuem o mesmo conjunto (vazio) de caracteres, deve retornar True
    assert same_chars('', '') == True


def test_c8_r1():
    # [R1/fronteira] Uma string vazia e outra não vazia têm conjuntos diferentes, deve retornar False
    assert same_chars('', 'abc') == False


def test_c9_r1():
    # [R1/fronteira] Uma única ocorrência do mesmo caractere em ambas, deve retornar True
    assert same_chars('a', 'a') == True


def test_c10_r1():
    # [R1/fronteira] Caracteres iguais porém com quantidades distintas de repetição são considerados iguais, deve retornar True
    assert same_chars('aaa', 'a') == True
