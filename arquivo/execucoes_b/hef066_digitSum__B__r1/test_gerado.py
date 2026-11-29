"""Testes gerados pela condição B (agente) para hef066_digitSum."""

import math

import pytest

from alvo import digitSum


def test_c1_r1():
    # [R1/fronteira] String vazia não contém caracteres maiúsculos, soma deve ser 0
    assert digitSum('') == 0


def test_c2_r1():
    # [R1/normal] Soma dos códigos ASCII apenas das letras maiúsculas 'A' (65) e 'B' (66) em 'abAB'
    assert digitSum('abAB') == 131


def test_c3_r1():
    # [R1/normal] Apenas a maiúscula 'C' (67) é somada em 'abcCd'; minúsculas são ignoradas
    assert digitSum('abcCd') == 67


def test_c4_r1():
    # [R1/normal] Apenas a maiúscula 'E' (69) é somada em 'helloE'
    assert digitSum('helloE') == 69


def test_c5_r1():
    # [R1/normal] Maiúsculas 'A' (65) e 'B' (66) em 'woArBld' somam 131
    assert digitSum('woArBld') == 131


def test_c6_r1():
    # [R1/normal] Maiúsculas 'A' (65) e 'X' (88) em 'aAaaaXa' somam 153
    assert digitSum('aAaaaXa') == 153


def test_c7_r1():
    # [R1/fronteira] String somente com minúsculas não possui maiúsculas, soma deve ser 0
    assert digitSum('abcdef') == 0


def test_c8_r1():
    # [R1/fronteira] Única letra maiúscula 'Z' (90) deve ser somada isoladamente
    assert digitSum('Z') == 90


def test_c9_r1():
    # [R1/fronteira] Somente maiúsculas 'A' (65) e 'Z' (90) nos extremos do intervalo, soma 155
    assert digitSum('AZ') == 155


def test_c10_r1():
    # [R1/fronteira] Caracteres não alfabéticos (dígitos e símbolos) não são maiúsculas e são ignorados, soma 0
    assert digitSum('123!@#') == 0
