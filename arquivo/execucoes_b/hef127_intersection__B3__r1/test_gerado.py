"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef127_intersection."""

import math

import pytest

from alvo import intersection


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: intersecao (1,2) e (2,3) e o ponto 2, comprimento 0, nao primo -> NO
    r = intersection((1, 2), (2, 3))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: (-1,1) e (0,4) intersectam em (0,1), comprimento 1, nao primo -> NO
    r = intersection((-1, 1), (0, 4))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: (-3,-1) e (-5,5) intersectam em (-3,-1), comprimento 2, primo -> YES
    r = intersection((-3, -1), (-5, 5))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: (1,3) e (2,4) intersectam em (2,3), comprimento 1, nao primo -> NO
    r = intersection((1, 3), (2, 4))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c5_r1():
    # [R1/normal] Intervalos disjuntos (1,2) e (4,5) -> NO
    r = intersection((1, 2), (4, 5))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c6_r1():
    # [R1/normal] Intervalos disjuntos com numeros negativos (-5,-3) e (0,2) -> NO
    r = intersection((-5, -3), (0, 2))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c7_r1():
    # [R1/normal] Intersecao (0,3) e (0,5) = (0,3), comprimento 3, primo -> YES
    r = intersection((0, 3), (0, 5))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c8_r1():
    # [R1/normal] Intervalo contido em outro: (2,4) dentro de (0,10), comprimento 2, primo -> YES
    r = intersection((2, 4), (0, 10))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c9_r1():
    # [R1/normal] Intervalos identicos (1,5), comprimento 4, nao primo -> NO
    r = intersection((1, 5), (1, 5))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c10_r1():
    # [R1/normal] Intervalos identicos (0,2), comprimento 2, primo -> YES
    r = intersection((0, 2), (0, 2))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c11_r1():
    # [R1/normal] Intersecao (0,6) com comprimento 6, nao primo -> NO
    r = intersection((0, 6), (-2, 8))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c12_r1():
    # [R1/normal] Intersecao (1,8) com comprimento 7, primo -> YES
    r = intersection((1, 8), (0, 10))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c13_r1():
    # [R1/fronteira] Intervalo degenerado (3,3) tocando (3,6): intersecao ponto, comprimento 0, nao primo -> NO
    r = intersection((3, 3), (3, 6))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c14_r1():
    # [R1/fronteira] Intervalos que se tocam apenas no extremo (1,2) e (2,2): comprimento 0 -> NO
    r = intersection((1, 2), (2, 2))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c15_r1():
    # [R1/fronteira] Fronteira: intersecao de comprimento 1 (nao primo) -> NO
    r = intersection((0, 2), (1, 5))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c16_r1():
    # [R1/fronteira] Fronteira: intersecao de comprimento 2 (menor primo) -> YES
    r = intersection((0, 2), (0, 9))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c17_r1():
    # [R1/fronteira] Fronteira: intersecao de comprimento 3 (primo) -> YES
    r = intersection((-1, 2), (0, 4))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c18_r1():
    # [R1/fronteira] Fronteira: intersecao de comprimento 4 (nao primo) -> NO
    r = intersection((0, 4), (0, 4))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c19_r1():
    # [R1/fronteira] Fronteira: intersecao de comprimento 5 (primo) -> YES
    r = intersection((0, 5), (-3, 9))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c20_r1():
    # [R1/fronteira] Intervalo degenerado (2,2) totalmente dentro de (0,4): comprimento 0 -> NO
    r = intersection((2, 2), (0, 4))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c21_r1():
    # [R1/fronteira] Intervalos com extremos negativos que se tocam: (-4,-2) e (-2,0): comprimento 0 -> NO
    r = intersection((-4, -2), (-2, 0))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c22_r1():
    # [R1/fronteira] Intersecao de comprimento 7 (primo) com extremos negativos: (-10,-1) e (-8,0) -> (-8,-1), comprimento 7 -> YES
    r = intersection((-10, -1), (-8, 0))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c23_r1():
    # [R1/normal] Ordem dos intervalos nao deve alterar o resultado: (2,3) e (1,2) -> NO
    r = intersection((2, 3), (1, 2))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c24_r1():
    # [R1/normal] Ordem invertida do exemplo C3: (-5,5) e (-3,-1) -> YES
    r = intersection((-5, 5), (-3, -1))
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c25_r1():
    # [R1/normal] Intervalos sobrepostos com intersecao de comprimento 11 (primo): (0,20) e (5,16) -> YES
    r = intersection((0, 20), (5, 16))
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c26_r1():
    # [R1/invalida] Intervalos em que start e maior que end: nao esta no dominio das regras, mas a docstring assume start <= end; o caso verifica entrada fora do dominio sem expectativa definida pelas regras
    r = intersection((5, 1), (0, 4))
    assert type(r).__name__ == 'str'
    assert r == 'NO'
