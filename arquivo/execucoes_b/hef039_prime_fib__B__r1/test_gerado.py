"""Testes gerados pela condição B (agente) para hef039_prime_fib."""

import math

import pytest

from alvo import prime_fib


def test_c1_r1():
    # [R1/normal] Primeiro número de Fibonacci que também é primo deve ser 2 (exemplo da docstring)
    assert prime_fib(1) == 2


def test_c2_r1():
    # [R1/normal] Segundo número de Fibonacci primo deve ser 3 (exemplo da docstring)
    assert prime_fib(2) == 3


def test_c3_r1():
    # [R1/normal] Terceiro termo da sequência de Fibonacci primos deve ser 5 (exemplo da docstring)
    assert prime_fib(3) == 5


def test_c4_r1():
    # [R1/normal] Quarto termo da sequência de Fibonacci primos deve ser 13 (exemplo da docstring)
    assert prime_fib(4) == 13


def test_c5_r1():
    # [R1/normal] Quinto termo da sequência de Fibonacci primos deve ser 89 (exemplo da docstring)
    assert prime_fib(5) == 89
