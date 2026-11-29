"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef139_special_factorial."""

import math

import pytest

from alvo import special_factorial


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: fatorial brasileiro de 4 (288)
    r = special_factorial(4)
    assert type(r).__name__ == 'int'
    assert r == 288


def test_c2_r1():
    # [R1/fronteira] Menor valor válido n=1 (resultado 1! = 1)
    r = special_factorial(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] n=2: 2! * 1! = 2
    r = special_factorial(2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c4_r1():
    # [R1/normal] n=3: 3! * 2! * 1! = 12
    r = special_factorial(3)
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c5_r1():
    # [R1/normal] n=5: 5! * 4! * 3! * 2! * 1! = 34560
    r = special_factorial(5)
    assert type(r).__name__ == 'int'
    assert r == 34560


def test_c6_r1():
    # [R1/normal] n=6, valor pequeno com vários fatores
    r = special_factorial(6)
    assert type(r).__name__ == 'int'
    assert r == 24883200


def test_c7_r1():
    # [R1/normal] n=7, verifica a multiplicação acumulada dos fatoriais decrescentes
    r = special_factorial(7)
    assert type(r).__name__ == 'int'
    assert r == 125411328000


def test_c8_r1():
    # [R1/fronteira] Fronteira logo acima do mínimo: n=10
    r = special_factorial(10)
    assert type(r).__name__ == 'int'
    assert r == 6658606584104736522240000000


def test_c9_r1():
    # [R1/normal] Passagem do argumento como keyword n=4
    r = special_factorial(n=4)
    assert type(r).__name__ == 'int'
    assert r == 288


def test_c10_r1():
    # [R1/normal] Keyword n=1 (fronteira inferior via kwargs)
    r = special_factorial(n=1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/invalida] n=0 está fora do domínio (n > 0)
    r = special_factorial(0)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/invalida] n negativo está fora do domínio (n > 0)
    r = special_factorial(-1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/invalida] n negativo maior em módulo, fora do domínio
    r = special_factorial(-5)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/normal] n=8, intermediário para checar crescimento monotônico
    r = special_factorial(8)
    assert type(r).__name__ == 'int'
    assert r == 5056584744960000


def test_c20_r1():
    # [R1/fronteira] n=9, logo antes de n=10 para checar continuidade da sequência
    r = special_factorial(9)
    assert type(r).__name__ == 'int'
    assert r == 1834933472251084800000
