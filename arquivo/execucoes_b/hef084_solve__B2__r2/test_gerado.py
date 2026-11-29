"""Testes gerados pela condição B2 (agente v2) para hef084_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] Exemplo da especificação: N=1000 tem soma de dígitos 1, binário '1'
    assert solve(1000) == '1'


def test_c2_r1():
    # [R1/normal] Exemplo da especificação: N=150 tem soma de dígitos 6, binário '110'
    assert solve(150) == '110'


def test_c3_r1():
    # [R1/normal] Exemplo da especificação: N=147 tem soma de dígitos 12, binário '1100'
    assert solve(147) == '1100'


def test_c4_r1():
    # [R1/fronteira] Limite inferior N=0: soma de dígitos 0, binário '0'
    assert solve(0) == '0'


def test_c5_r1():
    # [R1/fronteira] Limite superior N=10000: soma de dígitos 1, binário '1'
    assert solve(10000) == '1'


def test_c6_r1():
    # [R1/fronteira] Logo acima do limite inferior N=1: soma 1, binário '1'
    assert solve(1) == '1'


def test_c7_r1():
    # [R1/normal] N=9: soma 9, binário '1001'
    assert solve(9) == '1001'


def test_c8_r1():
    # [R1/normal] N=10: soma 1, binário '1'
    assert solve(10) == '1'


def test_c9_r1():
    # [R1/normal] N=11: soma 2, binário '10'
    assert solve(11) == '10'


def test_c10_r1():
    # [R1/normal] N=99: soma 18, binário '10010'
    assert solve(99) == '10010'


def test_c11_r1():
    # [R1/normal] N=100: soma 1, binário '1'
    assert solve(100) == '1'


def test_c12_r1():
    # [R1/normal] N=101: soma 2, binário '10'
    assert solve(101) == '10'


def test_c13_r1():
    # [R1/normal] N=999: soma 27, binário '11011'
    assert solve(999) == '11011'


def test_c14_r1():
    # [R1/normal] N=1234: soma 10, binário '1010'
    assert solve(1234) == '1010'


def test_c15_r1():
    # [R1/normal] N=5000: soma 5, binário '101'
    assert solve(5000) == '101'


def test_c16_r1():
    # [R1/normal] N=9999: soma 36, binário '100100'
    assert solve(9999) == '100100'


def test_c17_r1():
    # [R1/normal] N=8: soma 8, binário '1000'
    assert solve(8) == '1000'


def test_c18_r1():
    # [R1/normal] N=7: soma 7, binário '111'
    assert solve(7) == '111'


def test_c19_r1():
    # [R1/normal] N=2020: soma 4, binário '100'
    assert solve(2020) == '100'


def test_c20_r1():
    # [R1/normal] N=3333: soma 12, binário '1100'
    assert solve(3333) == '1100'


def test_c21_r1():
    # [R1/normal] N=4096: soma 19, binário '10011'
    assert solve(4096) == '10011'


def test_c22_r1():
    # [R1/normal] N=6000: soma 6, binário '110'
    assert solve(6000) == '110'
