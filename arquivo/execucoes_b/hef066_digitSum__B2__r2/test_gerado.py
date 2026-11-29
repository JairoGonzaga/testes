"""Testes gerados pela condição B2 (agente v2) para hef066_digitSum."""

import math

import pytest

from alvo import digitSum


def test_c1_r1():
    # [R1/normal] String vazia retorna 0 (nenhum caractere maiúsculo)
    assert digitSum('') == 0


def test_c2_r1():
    # [R1/normal] Apenas minúsculas retorna 0
    assert digitSum('abc') == 0


def test_c3_r1():
    # [R1/normal] Apenas uma letra minúscula retorna 0
    assert digitSum('z') == 0


def test_c4_r1():
    # [R1/normal] Uma única maiúscula 'A' (ASCII 65)
    assert digitSum('A') == 65


def test_c5_r1():
    # [R1/normal] Uma única maiúscula 'Z' (ASCII 90)
    assert digitSum('Z') == 90


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: 'abAB' soma 65+66=131
    assert digitSum('abAB') == 131


def test_c7_r1():
    # [R1/normal] Exemplo da docstring: 'abcCd' soma apenas 'C' (67)
    assert digitSum('abcCd') == 67


def test_c8_r1():
    # [R1/normal] Exemplo da docstring: 'helloE' soma apenas 'E' (69)
    assert digitSum('helloE') == 69


def test_c9_r1():
    # [R1/normal] Exemplo da docstring: 'woArBld' soma 'A'(65)+'B'(66)
    assert digitSum('woArBld') == 131


def test_c10_r1():
    # [R1/normal] Exemplo da docstring: 'aAaaaXa' soma 'A'(65)+'X'(88)
    assert digitSum('aAaaaXa') == 153


def test_c11_r1():
    # [R1/normal] Somente maiúsculas: 'ABC' = 65+66+67
    assert digitSum('ABC') == 198


def test_c12_r1():
    # [R1/normal] Maiúsculas repetidas são somadas: 'AAA' = 195
    assert digitSum('AAA') == 195


def test_c13_r1():
    # [R1/normal] Maiúsculas intercaladas com minúsculas e espaços: 'B' (66) + 'D' (68) = 134
    assert digitSum('a B c D') == 134


def test_c14_r1():
    # [R1/normal] Dígitos e símbolos são ignorados: apenas 'Q' (81)
    assert digitSum('1!2@3#Q') == 81


def test_c15_r1():
    # [R1/fronteira] Caractere logo antes de 'A' ('@', ASCII 64) não é maiúscula
    assert digitSum('@') == 0


def test_c16_r1():
    # [R1/fronteira] Caractere logo depois de 'Z' ('[', ASCII 91) não é maiúscula
    assert digitSum('[') == 0


def test_c17_r1():
    # [R1/fronteira] Caractere logo antes de 'a' ('`', ASCII 96) não conta, e 'a' minúscula tampouco
    assert digitSum('`a') == 0


def test_c18_r1():
    # [R1/fronteira] Maiúsculas 'Z' e 'A' nos limites do intervalo somadas corretamente
    assert digitSum('ZA') == 155


def test_c19_r1():
    # [R1/normal] Espaços em branco são ignorados
    assert digitSum('   ') == 0


def test_c20_r1():
    # [R1/normal] Caracteres não-ASCII (ex.: 'É') não são maiúsculas ASCII e são ignorados
    assert digitSum('aÉb') == 0
