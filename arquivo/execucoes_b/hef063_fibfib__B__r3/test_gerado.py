"""Testes gerados pela condição B (agente) para hef063_fibfib."""

import math

import pytest

from alvo import fibfib


def test_c1_r1():
    # [R1/fronteira] fibfib(0) deve retornar 0 (caso base)
    assert fibfib(0) == 0


def test_c2_r1():
    # [R1/fronteira] fibfib(1) deve retornar 0 (caso base)
    assert fibfib(1) == 0


def test_c3_r1():
    # [R1/fronteira] fibfib(2) deve retornar 1 (caso base)
    assert fibfib(2) == 1


def test_c4_r1():
    # [R1/normal] fibfib(3) aplica a recorrência: fibfib(2)+fibfib(1)+fibfib(0) = 1
    assert fibfib(3) == 1


def test_c5_r1():
    # [R1/normal] fibfib(4) = fibfib(3)+fibfib(2)+fibfib(1) = 2
    assert fibfib(4) == 2


def test_c6_r1():
    # [R1/normal] exemplo da docstring: fibfib(5) == 4
    assert fibfib(5) == 4


def test_c7_r1():
    # [R1/normal] fibfib(6) = fibfib(5)+fibfib(4)+fibfib(3) = 7
    assert fibfib(6) == 7


def test_c8_r1():
    # [R1/normal] fibfib(7) = fibfib(6)+fibfib(5)+fibfib(4) = 13
    assert fibfib(7) == 13


def test_c9_r1():
    # [R1/normal] exemplo da docstring: fibfib(8) == 24
    assert fibfib(8) == 24


def test_c10_r1():
    # [R1/normal] fibfib(10) segue a recorrência de três termos (valor 81)
    assert fibfib(10) == 81


def test_c11_r1():
    # [R1/normal] entrada grande: fibfib(20) deve ser computado corretamente (valor 39648)
    assert fibfib(20) == 39648
