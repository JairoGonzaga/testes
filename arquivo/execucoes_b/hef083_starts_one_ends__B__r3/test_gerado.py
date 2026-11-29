"""Testes gerados pela condição B (agente) para hef083_starts_one_ends."""

import math

import pytest

from alvo import starts_one_ends


def test_c1_r1():
    # [R1/normal] n=1: números de 1 dígito começando ou terminando em 1 é apenas o próprio 1
    assert starts_one_ends(1) == 1


def test_c2_r1():
    # [R1/normal] n=2: dezenas começando com 1 (10-19 = 10 números) mais terminados em 1 e não começados com 1 (21,31,...,91 = 8 números) totalizam 18
    assert starts_one_ends(2) == 18


def test_c3_r1():
    # [R1/normal] n=3: começando com 1 são 100 números; terminando em 1 e não começando com 1 são 80; total 180
    assert starts_one_ends(3) == 180


def test_c4_r1():
    # [R1/fronteira] n=4 valor intermediário de fórmula: começando com 1 são 1000; terminando em 1 e não começando com 1 são 800; total 1800
    assert starts_one_ends(4) == 1800


def test_c5_r1():
    # [R1/normal] n=5: começando com 1 são 10000; terminando em 1 e não começando com 1 são 8000; total 18000
    assert starts_one_ends(5) == 18000
