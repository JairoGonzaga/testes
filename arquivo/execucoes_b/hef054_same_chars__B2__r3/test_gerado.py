"""Testes gerados pela condição B2 (agente v2) para hef054_same_chars."""

import math

import pytest

from alvo import same_chars


def test_c1_r1():
    # [R1/normal] Mesmos caracteres distintos com repetições diferentes nas duas palavras (exemplo 1 da docstring)
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True


def test_c2_r1():
    # [R1/normal] Segunda palavra contém apenas os caracteres da primeira com repetições (exemplo 2)
    assert same_chars('abcd', 'dddddddabc') == True


def test_c3_r1():
    # [R1/normal] Inversão da ordem do caso anterior: a relação deve ser simétrica (exemplo 3)
    assert same_chars('dddddddabc', 'abcd') == True


def test_c4_r1():
    # [R1/normal] Primeira palavra tem caractere 'e' que não existe na segunda (exemplo 4)
    assert same_chars('eabcd', 'dddddddabc') == False


def test_c5_r1():
    # [R1/normal] Segunda palavra tem caractere 'e' extra que não existe na primeira (exemplo 5)
    assert same_chars('abcd', 'dddddddabce') == False


def test_c6_r1():
    # [R1/normal] Conjuntos de caracteres iguais mas 'e' ausente na segunda, com repetições diferentes (exemplo 6)
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') == False


def test_c7_r1():
    # [R1/fronteira] Ambas as palavras vazias: não há caracteres, portanto conjuntos iguais
    assert same_chars('', '') == True


def test_c8_r1():
    # [R1/fronteira] Uma palavra vazia e outra não vazia: conjuntos diferentes
    assert same_chars('', 'abc') == False


def test_c9_r1():
    # [R1/fronteira] Outra palavra vazia no lado oposto
    assert same_chars('abc', '') == False


def test_c10_r1():
    # [R1/normal] Palavras idênticas
    assert same_chars('abc', 'abc') == True


def test_c11_r1():
    # [R1/normal] Um único caractere igual nas duas palavras
    assert same_chars('a', 'a') == True


def test_c12_r1():
    # [R1/normal] Um único caractere, mas diferente
    assert same_chars('a', 'b') == False


def test_c13_r1():
    # [R1/normal] Mesmo conjunto de caracteres em ordem diferente
    assert same_chars('abc', 'cba') == True


def test_c14_r1():
    # [R1/normal] Mesmos caracteres com repetições em quantidades diferentes
    assert same_chars('aab', 'abbb') == True


def test_c15_r1():
    # [R1/normal] Primeira palavra é subconjunto próprio da segunda
    assert same_chars('abc', 'abcd') == False


def test_c16_r1():
    # [R1/normal] Segunda palavra é subconjunto próprio da primeira
    assert same_chars('abcd', 'abc') == False


def test_c17_r1():
    # [R1/normal] Diferença de caixa (maiúscula vs minúscula) torna os caracteres distintos
    assert same_chars('abc', 'ABC') == False


def test_c18_r1():
    # [R1/normal] Caracteres não alfabéticos (dígitos e símbolos) considerados como quaisquer outros caracteres
    assert same_chars('a1!', '!1a') == True


def test_c19_r1():
    # [R1/normal] Espaço presente em apenas uma das palavras torna os conjuntos diferentes
    assert same_chars('ab c', 'abc') == False


def test_c20_r1():
    # [R1/normal] Caractere Unicode não ASCII presente nas duas palavras
    assert same_chars('çãé', 'éçã') == True


def test_c21_r1():
    # [R1/normal] Caractere Unicode não ASCII presente em apenas uma palavra
    assert same_chars('çã', 'çãé') == False


def test_c22_r1():
    # [R1/invalida] Primeiro argumento não é string (inteiro)
    with pytest.raises(TypeError):
        same_chars(123, 'abc')


def test_c23_r1():
    # [R1/invalida] Segundo argumento não é string (None)
    with pytest.raises(TypeError):
        same_chars('abc', None)
