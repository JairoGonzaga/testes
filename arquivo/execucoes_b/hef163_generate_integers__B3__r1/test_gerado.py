"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef163_generate_integers."""

import math

import pytest

from alvo import generate_integers


def test_c1_r1():
    # [R1/normal] intervalo crescente com dígitos pares (exemplo da docstring)
    r = generate_integers(2, 8)
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 6, 8]


def test_c2_r1():
    # [R1/normal] ordem invertida de a e b deve dar o mesmo resultado (exemplo da docstring)
    r = generate_integers(8, 2)
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 6, 8]


def test_c3_r1():
    # [R1/normal] intervalo acima de 9 sem dígitos pares (exemplo da docstring)
    r = generate_integers(10, 14)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] intervalo de um único inteiro par
    r = generate_integers(4, 4)
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c5_r1():
    # [R1/normal] intervalo de um único inteiro ímpar
    r = generate_integers(5, 5)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/normal] intervalo que inclui apenas dígitos ímpares de 1 a 3
    r = generate_integers(1, 3)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c7_r1():
    # [R1/normal] intervalo que cruza o limite de 9 e inclui dígitos pares de 1 a 9
    r = generate_integers(7, 12)
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c8_r1():
    # [R1/normal] intervalo amplo que inclui todos os dígitos pares de 0 a 9
    r = generate_integers(1, 9)
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 6, 8]


def test_c9_r1():
    # [R1/normal] intervalo pequeno com um único dígito par no meio
    r = generate_integers(3, 5)
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c10_r1():
    # [R1/normal] ordem invertida com intervalo que inclui dígitos pares de 1 a 4
    r = generate_integers(4, 1)
    assert type(r).__name__ == 'list'
    assert r == [2, 4]


def test_c11_r1():
    # [R1/normal] intervalo que engloba dezenas com dígitos pares 12 a 18
    r = generate_integers(12, 18)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] limite inferior 2 e superior 2 (ambos o mesmo dígito par)
    r = generate_integers(2, 2)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c13_r1():
    # [R1/fronteira] limite inferior 1 e superior 1 (dígito ímpar isolado)
    r = generate_integers(1, 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] limite inferior 0 incluído no intervalo
    r = generate_integers(0, 2)
    assert type(r).__name__ == 'list'
    assert r == [0, 2]


def test_c15_r1():
    # [R1/fronteira] limite superior 9 incluído no intervalo, sem par além de 8
    r = generate_integers(8, 9)
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c16_r1():
    # [R1/fronteira] intervalo que começa no dígito par 8 e termina no 10
    r = generate_integers(8, 10)
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c17_r1():
    # [R1/fronteira] intervalo que termina exatamente em 10 sem dígito par além de 0 ausente
    r = generate_integers(9, 10)
    assert type(r).__name__ == 'list'
    assert r == []
