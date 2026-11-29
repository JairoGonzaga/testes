"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef127_intersection."""

import math

import pytest

from alvo import intersection


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: interseção (2,3) tem comprimento 1, não primo, retorna NO
    r = intersection((1, 3), (2, 4))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: intervalos (1,2) e (2,3) se tocam em 2, comprimento 0, retorna NO
    r = intersection((1, 2), (2, 3))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: intervalos com negativos, interseção (-1,1) de comprimento 2, primo, retorna YES
    r = intersection((-3, -1), (-5, 5))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: (-1,1) e (0,4) têm interseção (0,1) de comprimento 1, não primo, retorna NO
    r = intersection((-1, 1), (0, 4))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c5_r1():
    # [R1/normal] Interseção de comprimento 3 (primo) entre (1,5) e (2,8), retorna YES
    r = intersection((1, 5), (2, 8))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c6_r1():
    # [R1/normal] Interseção de comprimento 4 (não primo) entre (0,4) e (0,10), retorna NO
    r = intersection((0, 4), (0, 10))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c7_r1():
    # [R1/normal] Interseção de comprimento 2 (menor primo par) entre (0,2) e (0,5), retorna YES
    r = intersection((0, 2), (0, 5))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c8_r1():
    # [R1/normal] Intervalo contido no outro: (2,3) dentro de (1,6), comprimento 1, retorna NO
    r = intersection((2, 3), (1, 6))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c9_r1():
    # [R1/normal] Intervalos disjuntos (não se cruzam), retorna NO
    r = intersection((1, 2), (5, 7))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c10_r1():
    # [R1/normal] Intervalos disjuntos com negativos, retorna NO
    r = intersection((-10, -8), (-3, -1))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c11_r1():
    # [R1/normal] Mesmo intervalo nos dois lados, comprimento 4 (não primo), retorna NO
    r = intersection((0, 4), (0, 4))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c12_r1():
    # [R1/normal] Mesmo intervalo nos dois lados, comprimento 3 (primo), retorna YES
    r = intersection((1, 4), (1, 4))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c13_r1():
    # [R1/fronteira] Toque em um único ponto (fim de um = início do outro), comprimento 0, retorna NO
    r = intersection((0, 3), (3, 6))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c14_r1():
    # [R1/fronteira] Interseção de comprimento exatamente 1 (1 não é primo), retorna NO
    r = intersection((0, 3), (2, 6))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c15_r1():
    # [R1/fronteira] Interseção de comprimento 2 no limite inferior de primos, retorna YES
    r = intersection((0, 4), (2, 8))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c16_r1():
    # [R1/fronteira] Intervalos degenerados de um único ponto iguais, comprimento 0, retorna NO
    r = intersection((5, 5), (5, 5))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c17_r1():
    # [R1/fronteira] Ponto degenerado fora do outro intervalo, retorna NO
    r = intersection((7, 7), (0, 5))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c18_r1():
    # [R1/fronteira] Interseção de comprimento 7 (primo) com limites exatos, retorna YES
    r = intersection((0, 7), (0, 20))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c19_r1():
    # [R1/fronteira] Interseção de comprimento 9 (não primo) logo acima de um primo, retorna NO
    r = intersection((0, 9), (-5, 20))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c20_r1():
    # [R1/invalida] Intervalos cuja interseção se dá apenas em ponto negativo (comprimento 0), retorna NO
    r = intersection((-4, -2), (-2, -1))
    assert type(r).__name__ == 'str'
    assert r == 'NO'
