"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef066_digitSum."""

import math

import pytest

from alvo import digitSum


def test_c1_r1():
    # [R1/normal] string vazia retorna 0
    r = digitSum('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] somente letras minúsculas retorna 0
    r = digitSum('abc')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] uma única letra maiúscula soma seu código ASCII
    r = digitSum('A')
    assert type(r).__name__ == 'int'
    assert r == 65


def test_c4_r1():
    # [R1/normal] exemplo 'abAB' => 131 (apenas A e B maiúsculas)
    r = digitSum('abAB')
    assert type(r).__name__ == 'int'
    assert r == 131


def test_c5_r1():
    # [R1/normal] exemplo 'abcCd' => 67 (apenas C maiúsculo)
    r = digitSum('abcCd')
    assert type(r).__name__ == 'int'
    assert r == 67


def test_c6_r1():
    # [R1/normal] exemplo 'helloE' => 69
    r = digitSum('helloE')
    assert type(r).__name__ == 'int'
    assert r == 69


def test_c7_r1():
    # [R1/normal] exemplo 'woArBld' => 131
    r = digitSum('woArBld')
    assert type(r).__name__ == 'int'
    assert r == 131


def test_c8_r1():
    # [R1/normal] exemplo 'aAaaaXa' => 153
    r = digitSum('aAaaaXa')
    assert type(r).__name__ == 'int'
    assert r == 153


def test_c9_r1():
    # [R1/normal] somente maiúsculas, todas somadas
    r = digitSum('ABC')
    assert type(r).__name__ == 'int'
    assert r == 198


def test_c10_r1():
    # [R1/normal] maiúsculas repetidas são somadas a cada ocorrência
    r = digitSum('AA')
    assert type(r).__name__ == 'int'
    assert r == 130


def test_c11_r1():
    # [R1/normal] dígitos não são caracteres maiúsculos e não contribuem
    r = digitSum('a1B2')
    assert type(r).__name__ == 'int'
    assert r == 66


def test_c12_r1():
    # [R1/normal] espaços e pontuação não contribuem
    r = digitSum('A B.C!')
    assert type(r).__name__ == 'int'
    assert r == 198


def test_c13_r1():
    # [R1/fronteira] menor letra maiúscula 'A' (limite inferior do intervalo A-Z)
    r = digitSum('aA')
    assert type(r).__name__ == 'int'
    assert r == 65


def test_c14_r1():
    # [R1/fronteira] maior letra maiúscula 'Z' (limite superior do intervalo A-Z)
    r = digitSum('zZ')
    assert type(r).__name__ == 'int'
    assert r == 90


def test_c15_r1():
    # [R1/fronteira] caractere logo abaixo de 'A' ('@') não é maiúscula
    r = digitSum('@')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] caractere logo acima de 'Z' ('[') não é maiúscula
    r = digitSum('[')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] caractere logo abaixo de 'a' ('`') não é maiúscula
    r = digitSum('`')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/fronteira] caractere logo acima de 'z' ('{') não é maiúscula
    r = digitSum('{')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/normal] string longa com muitas maiúsculas espalhadas
    r = digitSum('aBcDeFgHiJ')
    assert type(r).__name__ == 'int'
    assert r == 350


def test_c20_r1():
    # [R1/normal] somente uma letra minúscula retorna 0
    r = digitSum('z')
    assert type(r).__name__ == 'int'
    assert r == 0
