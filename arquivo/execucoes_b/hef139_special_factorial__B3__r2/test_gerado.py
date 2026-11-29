"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef139_special_factorial."""

import math

import pytest

from alvo import special_factorial


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: special_factorial(4) deve ser 288
    r = special_factorial(4)
    assert type(r).__name__ == 'int'
    assert r == 288


def test_c2_r1():
    # [R1/fronteira] Menor valor válido n=1 (produto contém apenas 1!)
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
    # [R1/normal] n=7, verifica crescimento do produto com n maior
    r = special_factorial(7)
    assert type(r).__name__ == 'int'
    assert r == 125411328000


def test_c8_r1():
    # [R1/normal] n=8, mais um termo da sequência
    r = special_factorial(8)
    assert type(r).__name__ == 'int'
    assert r == 5056584744960000


def test_c9_r1():
    # [R1/normal] n=10, valor de dezena com produto grande mas calculável
    r = special_factorial(10)
    assert type(r).__name__ == 'int'
    assert r == 6658606584104736522240000000


def test_c10_r1():
    # [R1/fronteira] Fronteira logo acima de n=1: n=2 com entrada passada como keyword
    r = special_factorial(n=2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c11_r1():
    # [R1/normal] Chamada com keyword n=4 deve produzir o mesmo resultado do exemplo (288)
    r = special_factorial(n=4)
    assert type(r).__name__ == 'int'
    assert r == 288


def test_c12_r1():
    # [R1/normal] n=9, verifica a sequência em um valor ímpar além do exemplo
    r = special_factorial(9)
    assert type(r).__name__ == 'int'
    assert r == 1834933472251084800000


def test_c14_r1():
    # [R1/normal] n=12, valor maior para verificar a multiplicação acumulada
    r = special_factorial(12)
    assert type(r).__name__ == 'int'
    assert r == 127313963299399416749559771247411200000000000


def test_c15_r1():
    # [R1/invalida] n=0 está fora do domínio (a regra exige n > 0)
    r = special_factorial(0)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/invalida] n negativo está fora do domínio (a regra exige n > 0)
    r = special_factorial(-1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/invalida] n negativo maior em módulo, ainda fora do domínio
    r = special_factorial(-5)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/fronteira] Fronteira logo abaixo de n=1: n=0 já coberto; aqui n=-0 equivalente a zero via inteiro
    r = special_factorial(-0)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/normal] n=11, valor de ordem de grandeza maior para conferir o produto
    r = special_factorial(11)
    assert type(r).__name__ == 'int'
    assert r == 265790267296391946810949632000000000


def test_c20_r1():
    # [R1/normal] n=7 via keyword, checa que o parâmetro nomeado é aceito
    r = special_factorial(n=7)
    assert type(r).__name__ == 'int'
    assert r == 125411328000
