"""Testes gerados pela condição B2 (agente v2) para hef054_same_chars."""

import math

import pytest

from alvo import same_chars


def test_c1_r1():
    # [R1/normal] Mesmos caracteres distintos com repetições diferentes e caracteres extras só no primeiro (exemplo da docstring)
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True


def test_c2_r1():
    # [R1/normal] Segunda palavra contém apenas os caracteres de 'abcd' com repetições (exemplo da docstring)
    assert same_chars('abcd', 'dddddddabc') == True


def test_c3_r1():
    # [R1/normal] Ordem invertida dos argumentos do exemplo anterior, a relação é simétrica
    assert same_chars('dddddddabc', 'abcd') == True


def test_c4_r1():
    # [R1/normal] Primeira palavra tem 'e' que não aparece na segunda (exemplo da docstring)
    assert same_chars('eabcd', 'dddddddabc') == False


def test_c5_r1():
    # [R1/normal] Segunda palavra tem 'e' extra que não está na primeira (exemplo da docstring)
    assert same_chars('abcd', 'dddddddabce') == False


def test_c6_r1():
    # [R1/normal] Conjuntos de caracteres iguais, mas 'e' ausente na segunda palavra (exemplo da docstring)
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') == False


def test_c7_r1():
    # [R1/normal] Duas strings idênticas têm os mesmos caracteres
    assert same_chars('abc', 'abc') == True


def test_c8_r1():
    # [R1/normal] Mesmo conjunto de caracteres com diferentes quantidades de cada um
    assert same_chars('aabbcc', 'abc') == True


def test_c9_r1():
    # [R1/normal] Mesmos caracteres em ordem diferente
    assert same_chars('abc', 'cba') == True


def test_c10_r1():
    # [R1/normal] Palavras completamente diferentes, sem caracteres em comum
    assert same_chars('abc', 'xyz') == False


def test_c11_r1():
    # [R1/normal] Palavras com caracteres em comum mas conjuntos diferentes
    assert same_chars('abc', 'abd') == False


def test_c12_r1():
    # [R1/normal] Diferença de caso: 'A' e 'a' são caracteres distintos
    assert same_chars('abc', 'ABC') == False


def test_c13_r1():
    # [R1/normal] Caractere de espaço presente em apenas uma das palavras
    assert same_chars('ab c', 'abc') == False


def test_c14_r1():
    # [R1/normal] Caracteres não ASCII iguais nas duas palavras
    assert same_chars('çãé', 'éçã') == True


def test_c15_r1():
    # [R1/normal] Caractere acentuado diferente de sua versão sem acento
    assert same_chars('é', 'e') == False


def test_c16_r1():
    # [R1/fronteira] Ambas as strings vazias: nenhum caractere, conjuntos iguais
    assert same_chars('', '') == True


def test_c17_r1():
    # [R1/fronteira] Uma string vazia e outra não vazia: conjuntos diferentes
    assert same_chars('', 'a') == False


def test_c18_r1():
    # [R1/fronteira] Caso inverso: string não vazia e string vazia
    assert same_chars('a', '') == False


def test_c19_r1():
    # [R1/fronteira] Um único caractere igual nas duas palavras
    assert same_chars('a', 'a') == True


def test_c20_r1():
    # [R1/fronteira] Um único caractere diferente em cada palavra
    assert same_chars('a', 'b') == False


def test_c21_r1():
    # [R1/fronteira] Palavra longa com um único caractere repetido 1000 vezes, comparada com palavra curta de mesmo conjunto
    assert same_chars('a' * 1000, 'aaaaa') == True


def test_c22_r1():
    # [R1/normal] Caractere presente no primeiro e ausente no segundo, mesmo com repetições
    assert same_chars('aaaab', 'aaaa') == False
