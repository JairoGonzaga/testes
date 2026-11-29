"""Testes gerados pela condição B (agente) para hef055_fib."""

import math

import pytest

from alvo import fib


def test_c1_r1():
    # [R1/normal] fib(10) deve retornar 55 conforme o exemplo da docstring
    assert fib(10) == 55


def test_c2_r1():
    # [R1/normal] fib(1) deve retornar 1 conforme o exemplo da docstring
    assert fib(1) == 1


def test_c3_r1():
    # [R1/normal] fib(8) deve retornar 21 conforme o exemplo da docstring
    assert fib(8) == 21
