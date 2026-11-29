"""Testes gerados pela condição B (agente) para hef060_sum_to_n."""

import math

import pytest

from alvo import sum_to_n


def test_c1_r1():
    # [R1/normal] Soma de 1 a 30 deve resultar em 465, conforme exemplo da docstring
    assert sum_to_n(30) == 465


def test_c2_r1():
    # [R1/normal] Soma de 1 a 100 deve resultar em 5050, conforme exemplo da docstring
    assert sum_to_n(100) == 5050


def test_c3_r1():
    # [R1/normal] Soma de 1 a 5 deve resultar em 15, conforme exemplo da docstring
    assert sum_to_n(5) == 15


def test_c4_r1():
    # [R1/normal] Soma de 1 a 10 deve resultar em 55, conforme exemplo da docstring
    assert sum_to_n(10) == 55


def test_c5_r1():
    # [R1/fronteira] Menor valor de n exemplificado (n=1) deve retornar 1, conforme exemplo da docstring
    assert sum_to_n(1) == 1
