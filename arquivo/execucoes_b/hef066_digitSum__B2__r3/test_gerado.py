"""Testes gerados pela condição B2 (agente v2) para hef066_digitSum."""

import math

import pytest

from alvo import digitSum


def test_c1_r1():
    # [R1/normal] String vazia retorna 0 (nenhum caractere maiúsculo)
    assert digitSum('') == 0


def test_c2_r1():
    # [R1/normal] Somente minúsculas retorna 0
    assert digitSum('abcdef') == 0


def test_c3_r1():
    # [R1/normal] Caso do exemplo 'abAB': soma de A(65)+B(66)=131
    assert digitSum('abAB') == 131


def test_c4_r1():
    # [R1/normal] Caso do exemplo 'abcCd': apenas C(67) é maiúscula
    assert digitSum('abcCd') == 67


def test_c5_r1():
    # [R1/normal] Caso do exemplo 'helloE': apenas E(69)
    assert digitSum('helloE') == 69


def test_c6_r1():
    # [R1/normal] Caso do exemplo 'woArBld': A(65)+B(66)=131
    assert digitSum('woArBld') == 131


def test_c7_r1():
    # [R1/normal] Caso do exemplo 'aAaaaXa': A(65)+X(88)=153
    assert digitSum('aAaaaXa') == 153


def test_c8_r1():
    # [R1/normal] Somente maiúsculas: soma de A,B,C = 65+66+67=198
    assert digitSum('ABC') == 198


def test_c9_r1():
    # [R1/normal] Uma única maiúscula 'Z' retorna seu código ASCII 90
    assert digitSum('Z') == 90


def test_c10_r1():
    # [R1/normal] Uma única maiúscula 'A' retorna 65 (menor código de maiúscula)
    assert digitSum('A') == 65


def test_c11_r1():
    # [R1/normal] Maiúscula repetida é somada a cada ocorrência: 'AAA' = 195
    assert digitSum('AAA') == 195


def test_c12_r1():
    # [R1/normal] Somente caracteres não alfabéticos (dígitos e símbolos) retornam 0
    assert digitSum('123 !@#') == 0


def test_c13_r1():
    # [R1/fronteira] Caractere imediatamente abaixo de 'A' (ASCII '@'=64) não deve ser somado
    assert digitSum('@') == 0


def test_c14_r1():
    # [R1/fronteira] Caractere imediatamente acima de 'Z' (ASCII '['=91) não deve ser somado
    assert digitSum('[') == 0


def test_c15_r1():
    # [R1/fronteira] Limite superior 'Z'(90) incluído, 'z'(122) minúscula ignorada: 'Zz' = 90
    assert digitSum('Zz') == 90


def test_c16_r1():
    # [R1/fronteira] Caractere 'a'(97), logo acima de 'Z', não é maiúscula: 'a' = 0
    assert digitSum('a') == 0


def test_c17_r1():
    # [R1/normal] Espaços e maiúsculas misturados: 'A B C' = 198
    assert digitSum('A B C') == 198


def test_c18_r1():
    # [R1/normal] Maiúsculas no início e no fim com minúsculas no meio: 'Xabc Y' = 88+89=177
    assert digitSum('Xabc Y') == 177


def test_c19_r1():
    # [R1/normal] Maiúsculas não-ASCII ignoradas: 'é' não conta, apenas 'Q'(81) = 81
    assert digitSum('éQ') == 81


def test_c20_r1():
    # [R1/invalida] Entrada não-string (None) deve gerar exceção
    with pytest.raises(TypeError):
        digitSum(None)
