"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef039_prime_fib."""

import math

import pytest

from alvo import prime_fib


def test_c1_r1():
    # [R1/normal] Primeiro número que é Fibonacci e primo (exemplo da docstring)
    r = prime_fib(1)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] Segundo termo da sequência de Fibonacci-primos (exemplo da docstring)
    r = prime_fib(2)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/normal] Terceiro termo da sequência de Fibonacci-primos (exemplo da docstring)
    r = prime_fib(3)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c4_r1():
    # [R1/normal] Quarto termo da sequência de Fibonacci-primos (exemplo da docstring)
    r = prime_fib(4)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c5_r1():
    # [R1/normal] Quinto termo da sequência de Fibonacci-primos (exemplo da docstring)
    r = prime_fib(5)
    assert type(r).__name__ == 'int'
    assert r == 89


def test_c6_r1():
    # [R1/normal] Sexto termo da sequência, valor ainda pequeno e verificável
    r = prime_fib(6)
    assert type(r).__name__ == 'int'
    assert r == 233


def test_c7_r1():
    # [R1/normal] Sétimo termo da sequência de Fibonacci-primos
    r = prime_fib(7)
    assert type(r).__name__ == 'int'
    assert r == 1597


def test_c8_r1():
    # [R1/normal] Oitavo termo da sequência de Fibonacci-primos
    r = prime_fib(8)
    assert type(r).__name__ == 'int'
    assert r == 28657


def test_c9_r1():
    # [R1/normal] Nono termo da sequência de Fibonacci-primos
    r = prime_fib(9)
    assert type(r).__name__ == 'int'
    assert r == 514229


def test_c10_r1():
    # [R1/normal] Décimo termo da sequência de Fibonacci-primos
    r = prime_fib(10)
    assert type(r).__name__ == 'int'
    assert r == 433494437


def test_c14_r1():
    # [R1/fronteira] Termo intermediário próximo a 13 (n = 4 já coberto; aqui n = 11 para avançar além do exemplo)
    r = prime_fib(11)
    assert type(r).__name__ == 'int'
    assert r == 2971215073


def test_c19_r1():
    # [R1/normal] Passagem por kwargs com nome do parâmetro n
    r = prime_fib(n=3)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c20_r1():
    # [R1/normal] Quarto termo passado por kwargs, verificando equivalência com posicional
    r = prime_fib(n=4)
    assert type(r).__name__ == 'int'
    assert r == 13
