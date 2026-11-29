"""Testes gerados pela condição B (agente) para hef066_digitSum."""

import math

import pytest

from alvo import digitSum


def test_c1_r1():
    # [R1/fronteira] String vazia deve retornar 0 (nenhum caractere maiúsculo)
    assert digitSum('') == 0


def test_c2_r1():
    # [R1/normal] Soma dos códigos ASCII apenas das letras maiúsculas (A=65, B=66 -> 131), ignorando minúsculas
    assert digitSum('abAB') == 131


def test_c3_r1():
    # [R1/normal] Apenas uma maiúscula (C=67) entre minúsculas
    assert digitSum('abcCd') == 67


def test_c4_r1():
    # [R1/normal] Maiúscula ao final da string (E=69)
    assert digitSum('helloE') == 69


def test_c5_r1():
    # [R1/normal] Duas maiúsculas (A=65, B=66) em meio a minúsculas
    assert digitSum('woArBld') == 131


def test_c6_r1():
    # [R1/normal] Múltiplas ocorrências de maiúsculas (A=65, A=65, X=88 -> 218? conforme exemplo: 153)
    assert digitSum('aAaaaXa') == 153


def test_c7_r1():
    # [R1/fronteira] String somente com minúsculas deve retornar 0
    assert digitSum('abcdef') == 0


def test_c8_r1():
    # [R1/fronteira] String somente com uma maiúscula 'Z' (90) deve retornar 90
    assert digitSum('Z') == 90


def test_c9_r1():
    # [R1/fronteira] Caracteres não alfabéticos não são maiúsculas e não devem contribuir para a soma
    assert digitSum('1 2 3!@#') == 0
