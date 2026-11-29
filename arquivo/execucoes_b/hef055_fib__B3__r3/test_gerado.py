"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef055_fib."""

import math

import pytest

from alvo import fib


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: fib(10) deve retornar 55
    r = fib(10)
    assert type(r).__name__ == 'int'
    assert r == 55


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: fib(1) deve retornar 1
    r = fib(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: fib(8) deve retornar 21
    r = fib(8)
    assert type(r).__name__ == 'int'
    assert r == 21


def test_c4_r1():
    # [R1/normal] Segundo termo da sequência de Fibonacci
    r = fib(2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] Terceiro termo da sequência
    r = fib(3)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c6_r1():
    # [R1/normal] Quarto termo da sequência
    r = fib(4)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c7_r1():
    # [R1/normal] Quinto termo da sequência
    r = fib(5)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/normal] Sexto termo da sequência
    r = fib(6)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c9_r1():
    # [R1/normal] Sétimo termo da sequência
    r = fib(7)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c10_r1():
    # [R1/normal] Nono termo da sequência
    r = fib(9)
    assert type(r).__name__ == 'int'
    assert r == 34


def test_c11_r1():
    # [R1/normal] Décimo segundo termo da sequência
    r = fib(12)
    assert type(r).__name__ == 'int'
    assert r == 144


def test_c12_r1():
    # [R1/normal] Vigésimo termo da sequência
    r = fib(20)
    assert type(r).__name__ == 'int'
    assert r == 6765


def test_c14_r1():
    # [R1/fronteira] Entrada n=0, limite inferior estendido da sequência (F(0)=0 na convenção clássica)
    r = fib(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Entrada n=30, valor moderadamente grande para checar a recorrência sem ser custoso
    r = fib(30)
    assert type(r).__name__ == 'int'
    assert r == 832040


def test_c17_r1():
    # [R1/fronteira] Entrada n=-1, abaixo do domínio natural; comportamento não definido nas regras
    r = fib(-1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/normal] Passagem do argumento por keyword 'n' com valor do exemplo da docstring
    r = fib(n=10)
    assert type(r).__name__ == 'int'
    assert r == 55


def test_c22_r1():
    # [R1/normal] Passagem por keyword 'n' com valor 1
    r = fib(n=1)
    assert type(r).__name__ == 'int'
    assert r == 1
