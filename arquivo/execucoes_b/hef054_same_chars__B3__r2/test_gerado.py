"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef054_same_chars."""

import math

import pytest

from alvo import same_chars


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mesmos caracteres distintos com repetições diferentes (True)
    r = same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: s1 contém os caracteres de s0 com repetições (True)
    r = same_chars('abcd', 'dddddddabc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com argumentos invertidos (True), verificando simetria
    r = same_chars('dddddddabc', 'abcd')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: s0 tem 'e' ausente em s1 (False)
    r = same_chars('eabcd', 'dddddddabc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: s1 tem 'e' extra não presente em s0 (False)
    r = same_chars('abcd', 'dddddddabce')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: 'z' aparece em ambas, mas 'e' de s0 falta em s1 (False)
    r = same_chars('eabcdzzzz', 'dddzzzzzzzddddabc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] Ambas as strings vazias: não há caracteres, conjuntos iguais (True)
    r = same_chars('', '')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] Uma string vazia e outra não vazia: conjuntos diferentes (False)
    r = same_chars('', 'a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Caso simétrico: string não vazia contra vazia (False)
    r = same_chars('a', '')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Um único caractere igual nas duas (True)
    r = same_chars('a', 'a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] Um único caractere diferente (False)
    r = same_chars('a', 'b')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Mesma palavra repetida em ambos os lados (True)
    r = same_chars('abc', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] Mesmo conjunto de caracteres, ordem diferente (True)
    r = same_chars('abc', 'cba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/fronteira] s1 contém um caractere a mais que s0 (False)
    r = same_chars('ab', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] s0 contém um caractere a mais que s1 (False)
    r = same_chars('abc', 'ab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] Diferença de caixa (maiúscula vs minúscula) torna os conjuntos diferentes (False)
    r = same_chars('abc', 'ABC')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] Caracteres não alfabéticos iguais nos dois lados (True)
    r = same_chars('a1-b', 'b-1a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] Espaço presente só em um dos lados (False)
    r = same_chars('ab c', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] Repetição excessiva de um único caractere em ambos os lados (True)
    r = same_chars('aaaa', 'aa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Caracteres completamente disjuntos (False)
    r = same_chars('xyz', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] Mesmos caracteres com repetições em posições intercaladas (True)
    r = same_chars('abab', 'bbaa')
    assert type(r).__name__ == 'bool'
    assert r == True
