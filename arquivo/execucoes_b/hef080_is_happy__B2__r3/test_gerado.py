"""Testes gerados pela condição B2 (agente v2) para hef080_is_happy."""

import math

import pytest

from alvo import is_happy


def test_c1_r1():
    # [R1/normal] string vazia tem comprimento menor que 3, logo não é feliz
    assert is_happy('') == False


def test_c2_r1():
    # [R1/normal] uma única letra não é feliz (comprimento < 3)
    assert is_happy('a') == False


def test_c3_r1():
    # [R1/normal] duas letras iguais não são feliz (comprimento < 3)
    assert is_happy('aa') == False


def test_c4_r1():
    # [R1/normal] duas letras distintas não são feliz (comprimento < 3)
    assert is_happy('ab') == False


def test_c5_r1():
    # [R1/fronteira] comprimento 3 com três letras distintas é feliz (limite inferior de comprimento)
    assert is_happy('abc') == True


def test_c6_r1():
    # [R1/fronteira] comprimento 2 com letras distintas não é feliz (um abaixo do limite)
    assert is_happy('xy') == False


def test_c7_r1():
    # [R1/normal] comprimento 4 com todas as letras distintas é feliz
    assert is_happy('abcd') == True


def test_c8_r1():
    # [R1/normal] exemplo da docstring: adb é feliz
    assert is_happy('adb') == True


def test_c9_r1():
    # [R1/normal] exemplo da docstring: xyy não é feliz (últimas três letras não são distintas)
    assert is_happy('xyy') == False


def test_c10_r1():
    # [R1/normal] exemplo da docstring: aabb não é feliz
    assert is_happy('aabb') == False


def test_c11_r1():
    # [R1/normal] exemplo da docstring: a não é feliz
    assert is_happy('a') == False


def test_c12_r1():
    # [R1/normal] exemplo da docstring: aa não é feliz
    assert is_happy('aa') == False


def test_c13_r1():
    # [R1/normal] comprimento 3 com primeiras duas letras iguais não é feliz
    assert is_happy('aab') == False


def test_c14_r1():
    # [R1/normal] comprimento 3 com primeira e última iguais não é feliz
    assert is_happy('aba') == False


def test_c15_r1():
    # [R1/normal] comprimento 3 com últimas duas letras iguais não é feliz
    assert is_happy('abb') == False


def test_c16_r1():
    # [R1/normal] comprimento 5 com todas as letras distintas é feliz
    assert is_happy('abcde') == True


def test_c17_r1():
    # [R1/normal] comprimento 5 em que um trio consecutivo tem letras repetidas (abcab tem trio 'cab' distinto, mas 'abca' não é trio; caso com repetição em trio: abcbd contém 'cbd' distinto e 'bcb' repetido) não é fel
    assert is_happy('abcbd') == False


def test_c18_r1():
    # [R1/normal] letra repetida a distância de 3 posições é aceita quando cada trio é distinto (abca: trios abc e bca são distintos)
    assert is_happy('abca') == True


def test_c19_r1():
    # [R1/normal] repetição no último trio torna a string infeliz (abcdd)
    assert is_happy('abcdd') == False


def test_c20_r1():
    # [R1/normal] repetição no primeiro trio torna a string infeliz (aabcd)
    assert is_happy('aabcd') == False


def test_c21_r1():
    # [R1/normal] string longa com todos os trios distintos (abcabcabc) é feliz
    assert is_happy('abcabcabc') == True


def test_c22_r1():
    # [R1/normal] string longa com um único trio repetido no meio (abcdefcfg, trio 'cfc') não é feliz
    assert is_happy('abcdefcfg') == False


def test_c23_r1():
    # [R1/normal] letras maiúsculas e minúsculas são caracteres distintos (aBc é feliz)
    assert is_happy('aBc') == True


def test_c24_r1():
    # [R1/normal] dígitos são tratados como letras distintas (123 é feliz)
    assert is_happy('123') == True
