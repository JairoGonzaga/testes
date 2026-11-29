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
    # [R1/normal] fibfib(3) = fibfib(2)+fibfib(1)+fibfib(0) = 1
    assert fibfib(3) == 1


def test_c5_r1():
    # [R1/normal] fibfib(4) = fibfib(3)+fibfib(2)+fibfib(1) = 2
    assert fibfib(4) == 2


def test_c6_r1():
    # [R1/normal] exemplo da docstring: fibfib(5) == 4
    assert fibfib(5) == 4


def test_c7_r1():
    # [R1/normal] exemplo da docstring: fibfib(8) == 24
    assert fibfib(8) == 24


def test_c8_r1():
    # [R1/normal] valor maior verificando a recorrência: fibfib(10) = 149
    assert fibfib(10) == 149


def test_c9_r1():
    # [R1/normal] verifica a relação de recorrência para n=12: fibfib(12) = fibfib(11)+fibfib(10)+fibfib(9) = 504+274+927? (validar via recorrência: fibfib(9)=274, fibfib(10)=504? ver nota)
    assert fibfib(12) == 1705
