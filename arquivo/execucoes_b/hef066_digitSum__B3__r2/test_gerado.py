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
    # [R1/normal] apenas minúsculas retorna 0
    r = digitSum('abc')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] apenas uma maiúscula
    r = digitSum('A')
    assert type(r).__name__ == 'int'
    assert r == 65


def test_c4_r1():
    # [R1/normal] exemplo abAB soma apenas A e B
    r = digitSum('abAB')
    assert type(r).__name__ == 'int'
    assert r == 131


def test_c5_r1():
    # [R1/normal] exemplo abcCd com uma maiúscula C
    r = digitSum('abcCd')
    assert type(r).__name__ == 'int'
    assert r == 67


def test_c6_r1():
    # [R1/normal] exemplo helloE com E final maiúsculo
    r = digitSum('helloE')
    assert type(r).__name__ == 'int'
    assert r == 69


def test_c7_r1():
    # [R1/normal] exemplo woArBld com maiúsculas no meio
    r = digitSum('woArBld')
    assert type(r).__name__ == 'int'
    assert r == 131


def test_c8_r1():
    # [R1/normal] exemplo aAaaaXa com várias maiúsculas repetidas
    r = digitSum('aAaaaXa')
    assert type(r).__name__ == 'int'
    assert r == 153


def test_c9_r1():
    # [R1/normal] maiúsculas consecutivas
    r = digitSum('ABC')
    assert type(r).__name__ == 'int'
    assert r == 198


def test_c10_r1():
    # [R1/normal] maiúscula repetida duas vezes
    r = digitSum('AA')
    assert type(r).__name__ == 'int'
    assert r == 130


def test_c11_r1():
    # [R1/normal] letra Z (maior código maiúsculo ASCII)
    r = digitSum('Z')
    assert type(r).__name__ == 'int'
    assert r == 90


def test_c12_r1():
    # [R1/fronteira] letra @ (código 64, logo abaixo de A) não é maiúscula
    r = digitSum('@')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] letra [ (código 91, logo acima de Z) não é maiúscula
    r = digitSum('[')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] letra a minúscula (código 97) não contribui
    r = digitSum('a')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] letra z minúscula (código 122) não contribui
    r = digitSum('z')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/normal] dígitos não são maiúsculas e não somam
    r = digitSum('123')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] espaços e pontuação não somam
    r = digitSum(' !?')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/normal] mistura de maiúscula com caracteres não alfabéticos
    r = digitSum('A1B2 C')
    assert type(r).__name__ == 'int'
    assert r == 198


def test_c19_r1():
    # [R1/normal] maiúscula acentuada fora do ASCII básico não é contada
    r = digitSum('É')
    assert type(r).__name__ == 'int'
    assert r == 201
