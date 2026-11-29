"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef066_digitSum."""

import math

import pytest

from alvo import digitSum


def test_c1_r1():
    # [R1/normal] string vazia retorna 0 (nenhum caractere maiúsculo)
    r = digitSum('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] exemplo da docstring: 'abAB' soma apenas os códigos de 'A' e 'B'
    r = digitSum('abAB')
    assert type(r).__name__ == 'int'
    assert r == 131


def test_c3_r1():
    # [R1/normal] exemplo da docstring: 'abcCd' com um único maiúsculo 'C'
    r = digitSum('abcCd')
    assert type(r).__name__ == 'int'
    assert r == 67


def test_c4_r1():
    # [R1/normal] exemplo da docstring: 'helloE' com um maiúsculo no final
    r = digitSum('helloE')
    assert type(r).__name__ == 'int'
    assert r == 69


def test_c5_r1():
    # [R1/normal] exemplo da docstring: 'woArBld' com dois maiúsculos no meio
    r = digitSum('woArBld')
    assert type(r).__name__ == 'int'
    assert r == 131


def test_c6_r1():
    # [R1/normal] exemplo da docstring: 'aAaaaXa' com maiúsculos 'A' e 'X'
    r = digitSum('aAaaaXa')
    assert type(r).__name__ == 'int'
    assert r == 153


def test_c7_r1():
    # [R1/normal] string apenas com minúsculas retorna 0
    r = digitSum('abcxyz')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] string apenas com maiúsculas soma todos os códigos
    r = digitSum('ABC')
    assert type(r).__name__ == 'int'
    assert r == 198


def test_c9_r1():
    # [R1/fronteira] único caractere maiúsculo 'A' (menor maiúsculo ASCII, código 65)
    r = digitSum('A')
    assert type(r).__name__ == 'int'
    assert r == 65


def test_c10_r1():
    # [R1/fronteira] único caractere maiúsculo 'Z' (maior maiúsculo ASCII, código 90)
    r = digitSum('Z')
    assert type(r).__name__ == 'int'
    assert r == 90


def test_c11_r1():
    # [R1/fronteira] caractere '@' (código 64, imediatamente antes de 'A') não é maiúsculo
    r = digitSum('@')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] caractere '[' (código 91, imediatamente após 'Z') não é maiúsculo
    r = digitSum('[')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] caractere 'a' (código 97, primeira minúscula) não é maiúsculo
    r = digitSum('a')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] caractere 'z' (código 122, última minúscula) não é maiúsculo
    r = digitSum('z')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/normal] dígitos e espaços não são maiúsculos e não contribuem para a soma
    r = digitSum('12 34 ')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/normal] pontuação e símbolos misturados com um maiúsculo
    r = digitSum('!?Q.;')
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c17_r1():
    # [R1/normal] string com um único caractere minúsculo retorna 0
    r = digitSum('q')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/normal] maiúsculos repetidos são somados cada um
    r = digitSum('AAA')
    assert type(r).__name__ == 'int'
    assert r == 195


def test_c19_r1():
    # [R1/normal] maiúsculos separados por espaços e minúsculas
    r = digitSum('a B c D')
    assert type(r).__name__ == 'int'
    assert r == 134


def test_c20_r1():
    # [R1/normal] string com um maiúsculo cercado de muitas minúsculas
    r = digitSum('abcdefghiJklmnop')
    assert type(r).__name__ == 'int'
    assert r == 74
