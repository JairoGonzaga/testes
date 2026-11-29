"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef063_fibfib."""

import math

import pytest

from alvo import fibfib


def test_c1_r1():
    # [R1/fronteira] caso base fibfib(0) == 0
    r = fibfib(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/fronteira] caso base fibfib(1) == 0
    r = fibfib(1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/fronteira] caso base fibfib(2) == 1
    r = fibfib(2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/normal] primeiro termo da recorrência, n=3 (fibfib(2)+fibfib(1)+fibfib(0) = 1)
    r = fibfib(3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] n=4 aplicando a recorrência sobre valores já calculados
    r = fibfib(4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c6_r1():
    # [R1/normal] exemplo da docstring fibfib(5) == 4
    r = fibfib(5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/normal] exemplo da docstring fibfib(8) == 24
    r = fibfib(8)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c8_r1():
    # [R1/normal] n=6, verifica a soma dos três termos anteriores
    r = fibfib(6)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c9_r1():
    # [R1/normal] n=7, continuidade da recorrência
    r = fibfib(7)
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c10_r1():
    # [R1/normal] n=10, valor intermediário pequeno
    r = fibfib(10)
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c11_r1():
    # [R1/normal] n=12, sequência crescente com valores ainda pequenos
    r = fibfib(12)
    assert type(r).__name__ == 'int'
    assert r == 274


def test_c12_r1():
    # [R1/fronteira] fronteira logo acima do caso base: n=3 com argumento passado como keyword
    r = fibfib(n=3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/normal] chamada com keyword n=5 deve produzir o mesmo resultado que a posicional
    r = fibfib(n=5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c14_r1():
    # [R1/normal] chamada com keyword n=8 para verificar equivalência com o exemplo da docstring
    r = fibfib(n=8)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c15_r1():
    # [R1/normal] n=9, verifica a recorrência após o exemplo da docstring
    r = fibfib(9)
    assert type(r).__name__ == 'int'
    assert r == 44


def test_c16_r1():
    # [R1/normal] n=15, entrada moderada para validar eficiência e recorrência
    r = fibfib(15)
    assert type(r).__name__ == 'int'
    assert r == 1705


def test_c17_r1():
    # [R1/normal] n=20, entrada ainda pequena e fácil de conferir por recorrência
    r = fibfib(20)
    assert type(r).__name__ == 'int'
    assert r == 35890


def test_c18_r1():
    # [R1/fronteira] n=0 chamado por keyword, garantindo o caso base mínimo
    r = fibfib(n=0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/fronteira] n=1 chamado por keyword, garantindo o segundo caso base
    r = fibfib(n=1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/fronteira] n=2 chamado por keyword, garantindo o terceiro caso base
    r = fibfib(n=2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/normal] n=11, valor intermediário entre os exemplos da docstring
    r = fibfib(11)
    assert type(r).__name__ == 'int'
    assert r == 149


def test_c22_r1():
    # [R1/normal] n=13, verifica crescimento contínuo da sequência
    r = fibfib(13)
    assert type(r).__name__ == 'int'
    assert r == 504
