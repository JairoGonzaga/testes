"""Testes gerados pela condição B (agente) para hef060_sum_to_n."""

import math

import pytest

from alvo import sum_to_n


def test_c1_r1():
    # [R1/normal] Soma de 1 a 30 retorna 465, conforme exemplo da docstring
    assert sum_to_n(30) == 465


def test_c2_r1():
    # [R1/normal] Soma de 1 a 100 retorna 5050, conforme exemplo da docstring
    assert sum_to_n(100) == 5050


def test_c3_r1():
    # [R1/normal] Soma de 1 a 5 retorna 15, conforme exemplo da docstring
    assert sum_to_n(5) == 15


def test_c4_r1():
    # [R1/normal] Soma de 1 a 10 retorna 55, conforme exemplo da docstring
    assert sum_to_n(10) == 55


def test_c5_r1():
    # [R1/fronteira] Menor valor de n explícito na docstring (n=1) retorna 1
    assert sum_to_n(1) == 1
