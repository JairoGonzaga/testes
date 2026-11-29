"""Testes gerados pela condição B (agente) para hef084_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] N=1000: soma dos dígitos é 1, em binário '1'
    assert solve(1000) == '1'


def test_c2_r1():
    # [R1/normal] N=150: soma dos dígitos é 6, em binário '110'
    assert solve(150) == '110'


def test_c3_r1():
    # [R1/normal] N=147: soma dos dígitos é 12, em binário '1100'
    assert solve(147) == '1100'


def test_c4_r1():
    # [R1/fronteira] N=0 (limite inferior): soma dos dígitos é 0, em binário '0'
    assert solve(0) == '0'


def test_c5_r1():
    # [R1/fronteira] N=10000 (limite superior): soma dos dígitos é 1, em binário '1'
    assert solve(10000) == '1'


def test_c6_r1():
    # [R1/normal] N=9: soma dos dígitos é 9, em binário '1001'
    assert solve(9) == '1001'


def test_c7_r1():
    # [R1/normal] N=5: soma dos dígitos é 5, em binário '101' (dígito único)
    assert solve(5) == '101'


def test_c8_r1():
    # [R1/normal] N=99: soma dos dígitos é 18, em binário '10010'
    assert solve(99) == '10010'


def test_c9_r1():
    # [R1/normal] N=9999: soma dos dígitos é 36, em binário '100100'
    assert solve(9999) == '100100'
