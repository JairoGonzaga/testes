"""Testes gerados pela condição B2 (agente v2) para hef066_digitSum."""

import math

import pytest

from alvo import digitSum


def test_c1_r1():
    # [R1/normal] String vazia retorna 0 (nenhum caractere maiúsculo)
    assert digitSum('') == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'abAB' soma apenas 'A' (65) e 'B' (66) = 131
    assert digitSum('abAB') == 131


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'abcCd' soma apenas 'C' (67)
    assert digitSum('abcCd') == 67


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'helloE' soma apenas 'E' (69)
    assert digitSum('helloE') == 69


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 'woArBld' soma 'A' (65) e 'B' (66) = 131
    assert digitSum('woArBld') == 131


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: 'aAaaaXa' soma 'A' (65) e 'X' (88) = 153
    assert digitSum('aAaaaXa') == 153


def test_c7_r1():
    # [R1/normal] String somente com minúsculas retorna 0
    assert digitSum('abcdefxyz') == 0


def test_c8_r1():
    # [R1/normal] String somente com maiúsculas soma todos os códigos ASCII
    assert digitSum('ABC') == 198


def test_c9_r1():
    # [R1/normal] Uma única letra maiúscula retorna seu código ASCII
    assert digitSum('A') == 65


def test_c10_r1():
    # [R1/normal] Uma única letra minúscula retorna 0
    assert digitSum('a') == 0


def test_c11_r1():
    # [R1/fronteira] Primeira letra maiúscula 'A' (limite inferior do intervalo A-Z) é somada
    assert digitSum('aA') == 65


def test_c12_r1():
    # [R1/fronteira] Última letra maiúscula 'Z' (limite superior do intervalo A-Z) é somada
    assert digitSum('zZ') == 90


def test_c13_r1():
    # [R1/fronteira] Caractere imediatamente antes de 'A' ('@', código 64) não é maiúscula e não é somado
    assert digitSum('@') == 0


def test_c14_r1():
    # [R1/fronteira] Caractere imediatamente após 'Z' ('[', código 91) não é maiúscula e não é somado
    assert digitSum('[') == 0


def test_c15_r1():
    # [R1/fronteira] Caractere imediatamente após 'z' ('{', código 123) não é letra maiúscula e não é somado
    assert digitSum('{') == 0


def test_c16_r1():
    # [R1/normal] Dígitos e símbolos não são maiúsculas e não são somados
    assert digitSum('123!@#') == 0


def test_c17_r1():
    # [R1/normal] Espaços e pontuação misturados com maiúsculas: somente as maiúsculas são somadas
    assert digitSum('A b, C. 1 D!') == 262


def test_c18_r1():
    # [R1/normal] Maiúsculas repetidas são somadas cada vez que aparecem
    assert digitSum('AAAA') == 260


def test_c19_r1():
    # [R1/normal] Maiúscula no início e no fim da string é somada corretamente
    assert digitSum('Xyz Q') == 170


def test_c20_r1():
    # [R1/normal] Caracteres não ASCII (acentuados) não são maiúsculas ASCII e não são somados
    assert digitSum('éÉ') == 0
