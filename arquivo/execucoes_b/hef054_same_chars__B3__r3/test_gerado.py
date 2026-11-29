"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef054_same_chars."""

import math

import pytest

from alvo import same_chars


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mesmos caracteres distintos (a,b,c,d,e,z) com repetições diferentes, esperado True
    r = same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] s1 contém os mesmos caracteres de s0 com repetições diferentes, esperado True
    r = same_chars('abcd', 'dddddddabc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Ordem inversa dos argumentos do caso anterior, esperado True (simetria)
    r = same_chars('dddddddabc', 'abcd')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] s0 tem 'e' que não existe em s1, esperado False
    r = same_chars('eabcd', 'dddddddabc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] s1 tem 'e' que não existe em s0, esperado False
    r = same_chars('abcd', 'dddddddabce')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Mesmo conjunto de caracteres mas 'e' ausente em s1 com z repetido, esperado False
    r = same_chars('eabcdzzzz', 'dddzzzzzzzddddabc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] Ambas as strings vazias: conjuntos de caracteres iguais (vazios)
    r = same_chars('', '')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] Uma string vazia e outra não vazia: conjuntos diferentes
    r = same_chars('', 'a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Simetria com string vazia à direita
    r = same_chars('a', '')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Um único caractere igual nas duas strings
    r = same_chars('a', 'a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] Um único caractere diferente nas duas strings
    r = same_chars('a', 'b')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Mesmo caractere repetido em ambas, quantidades diferentes de repetição
    r = same_chars('aaaa', 'a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] Strings idênticas
    r = same_chars('abc', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/fronteira] Mesmos caracteres em ordem diferente, sem repetição
    r = same_chars('abc', 'cba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Diferença apenas em maiúscula vs minúscula (caracteres distintos)
    r = same_chars('abc', 'ABC')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] Caractere de espaço presente em s0 e ausente em s1
    r = same_chars('a b', 'ab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] Caracteres não alfabéticos (dígitos) iguais em ambas, com repetição diferente
    r = same_chars('12321', '123')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] Conjuntos com mesma quantidade de caracteres distintos mas letras diferentes
    r = same_chars('abc', 'abd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] s1 é superconjunto de s0 com caractere extra no meio, esperado False
    r = same_chars('abc', 'abxc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] s0 é superconjunto de s1 (caractere extra em s0), esperado False
    r = same_chars('abxc', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] Strings longas com mesmo conjunto de caracteres e repetições distintas
    r = same_chars('abcabcabc', 'cccbbbaaa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] Strings longas diferindo por um único caractere no final
    r = same_chars('abcabcabc', 'abcabcabcd')
    assert type(r).__name__ == 'bool'
    assert r == False
