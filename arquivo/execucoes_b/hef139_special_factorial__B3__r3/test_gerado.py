"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef139_special_factorial."""

import math

import pytest

from alvo import special_factorial


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=4 deve retornar 288
    r = special_factorial(4)
    assert type(r).__name__ == 'int'
    assert r == 288


def test_c2_r1():
    # [R1/fronteira] Menor valor válido n=1: apenas 1! = 1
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
    # [R1/normal] n=6, valor intermediário pequeno da sequência
    r = special_factorial(6)
    assert type(r).__name__ == 'int'
    assert r == 24883200


def test_c7_r1():
    # [R1/normal] n=7, valor pequeno de crescimento rápido
    r = special_factorial(7)
    assert type(r).__name__ == 'int'
    assert r == 125411328000


def test_c8_r1():
    # [R1/normal] n=8, verificação de multiplicação em cadeia
    r = special_factorial(8)
    assert type(r).__name__ == 'int'
    assert r == 5056584744960000


def test_c9_r1():
    # [R1/fronteira] n=0 está fora do domínio (n > 0); regra não define saída, testa apenas limite inferior exclusivo
    r = special_factorial(0)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c10_r1():
    # [R1/invalida] n negativo, fora do domínio (n > 0)
    r = special_factorial(-1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/invalida] n negativo maior em módulo, fora do domínio
    r = special_factorial(-5)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/normal] n=9, verificação com entrada ímpar próxima ao exemplo
    r = special_factorial(9)
    assert type(r).__name__ == 'int'
    assert r == 1834933472251084800000


def test_c13_r1():
    # [R1/normal] n=10, entrada redonda pequena
    r = special_factorial(10)
    assert type(r).__name__ == 'int'
    assert r == 6658606584104736522240000000


def test_c14_r1():
    # [R1/normal] n=4 passado como argumento nomeado, mesmo resultado do exemplo
    r = special_factorial(n=4)
    assert type(r).__name__ == 'int'
    assert r == 288


def test_c15_r1():
    # [R1/normal] n=2 passado como argumento nomeado, valor de fronteira próximo ao mínimo
    r = special_factorial(n=2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c16_r1():
    # [R1/normal] n=11, valor ímpar pequeno adicional
    r = special_factorial(11)
    assert type(r).__name__ == 'int'
    assert r == 265790267296391946810949632000000000


def test_c17_r1():
    # [R1/normal] n=12, valor par pequeno adicional
    r = special_factorial(12)
    assert type(r).__name__ == 'int'
    assert r == 127313963299399416749559771247411200000000000
