"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef039_prime_fib."""

import math

import pytest

from alvo import prime_fib


def test_c1_r1():
    # [R1/normal] primeiro número que é Fibonacci e primo (exemplo da docstring)
    r = prime_fib(1)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] segundo número Fibonacci primo (exemplo da docstring)
    r = prime_fib(2)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/normal] terceiro termo da sequência de Fibonacci primos (exemplo da docstring)
    r = prime_fib(3)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c4_r1():
    # [R1/normal] quarto termo da sequência (exemplo da docstring)
    r = prime_fib(4)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c5_r1():
    # [R1/normal] quinto termo da sequência (exemplo da docstring)
    r = prime_fib(5)
    assert type(r).__name__ == 'int'
    assert r == 89


def test_c6_r1():
    # [R1/normal] sexto termo, verifica continuidade da sequência
    r = prime_fib(6)
    assert type(r).__name__ == 'int'
    assert r == 233


def test_c7_r1():
    # [R1/normal] sétimo termo, verifica continuidade da sequência
    r = prime_fib(7)
    assert type(r).__name__ == 'int'
    assert r == 1597


def test_c8_r1():
    # [R1/normal] oitavo termo, verifica continuidade da sequência
    r = prime_fib(8)
    assert type(r).__name__ == 'int'
    assert r == 28657


def test_c9_r1():
    # [R1/normal] nono termo, verifica continuidade da sequência
    r = prime_fib(9)
    assert type(r).__name__ == 'int'
    assert r == 514229


def test_c10_r1():
    # [R1/normal] décimo termo, verifica continuidade da sequência
    r = prime_fib(10)
    assert type(r).__name__ == 'int'
    assert r == 433494437


def test_c11_r1():
    # [R1/normal] décimo primeiro termo, verifica continuidade da sequência
    r = prime_fib(11)
    assert type(r).__name__ == 'int'
    assert r == 2971215073


def test_c19_r1():
    # [R1/normal] passagem do argumento por keyword
    r = prime_fib(n=3)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c20_r1():
    # [R1/normal] passagem por keyword com outro termo da sequência
    r = prime_fib(n=4)
    assert type(r).__name__ == 'int'
    assert r == 13
