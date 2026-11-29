"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef054_same_chars."""

import math

import pytest

from alvo import same_chars


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: mesmos caracteres distintos com repetições diferentes e caracteres extras em ambas as palavras
    r = same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: s1 contém apenas os caracteres de s0 com repetições
    r = same_chars('abcd', 'dddddddabc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: a comparação é simétrica, ordem dos argumentos invertida
    r = same_chars('dddddddabc', 'abcd')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Exemplo 4 da docstring: s0 tem o caractere 'e' que não existe em s1
    r = same_chars('eabcd', 'dddddddabc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] Exemplo 5 da docstring: s1 tem o caractere 'e' extra que não existe em s0
    r = same_chars('abcd', 'dddddddabce')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Exemplo 6 da docstring: mesmos caracteres mas com contagem de 'z' diferente em s1 comparado ao esperado pelo conjunto
    r = same_chars('eabcdzzzz', 'dddzzzzzzzddddabc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] Ambas as strings vazias: nenhum caractere em nenhuma delas
    r = same_chars('', '')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] Uma string vazia e outra não vazia com um caractere
    r = same_chars('', 'a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Uma string de um único caractere contra a mesma string de um único caractere
    r = same_chars('a', 'a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/fronteira] Um único caractere em cada lado, caracteres diferentes
    r = same_chars('a', 'b')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/fronteira] Strings idênticas com um único caractere repetido várias vezes em um dos lados
    r = same_chars('aaaa', 'a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/fronteira] Strings idênticas iguais
    r = same_chars('abc', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/normal] Mesmo conjunto de caracteres com ordem totalmente diferente
    r = same_chars('abc', 'cba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] Mesmo conjunto de caracteres, mas um lado tem caractere a mais que o outro (sufixo extra)
    r = same_chars('abc', 'abcd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] Caracteres com maiúsculas e minúsculas diferentes devem ser considerados distintos
    r = same_chars('aB', 'Ba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] Caracteres não alfabéticos (dígitos e símbolos) com mesmo conjunto
    r = same_chars('1!2', '21!')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/normal] Caracteres não alfabéticos presentes apenas em um lado
    r = same_chars('1!2', '12')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] Espaço em um lado e não no outro
    r = same_chars('a b', 'ab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] Caracteres acentuados iguais em ambos os lados
    r = same_chars('ação', 'ãoçá')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] Mesmo conjunto de caracteres com repetições em ordens intercaladas
    r = same_chars('aabbcc', 'abcabc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] Um caractere de s0 completamente ausente de s1 com s1 maior
    r = same_chars('xyz', 'xyzw')
    assert type(r).__name__ == 'bool'
    assert r == False
