"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef102_choose_num."""

import math

import pytest

from alvo import choose_num


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: maior par no intervalo [12, 15] é 14
    r = choose_num(12, 15)
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: x > y, intervalo vazio, retorna -1
    r = choose_num(13, 12)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c3_r1():
    # [R1/normal] Intervalo com um único inteiro par nos extremos: [2, 2] retorna 2
    r = choose_num(2, 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c4_r1():
    # [R1/normal] Intervalo com um único inteiro ímpar: [3, 3] não há par, retorna -1
    r = choose_num(3, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c5_r1():
    # [R1/normal] Intervalo [1, 2]: maior par é 2
    r = choose_num(1, 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c6_r1():
    # [R1/normal] Intervalo [5, 7]: maior par é 6
    r = choose_num(5, 7)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c7_r1():
    # [R1/normal] Intervalo [5, 6]: maior par é 6 (extremo superior par)
    r = choose_num(5, 6)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c8_r1():
    # [R1/normal] Intervalo [10, 20]: maior par é 20
    r = choose_num(10, 20)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c9_r1():
    # [R1/normal] Intervalo [7, 9] composto só por ímpares: retorna -1
    r = choose_num(7, 9)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c10_r1():
    # [R1/normal] Intervalo [4, 4] com par único no extremo
    r = choose_num(4, 4)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c11_r1():
    # [R1/normal] Intervalo [1, 1] com único ímpar, retorna -1
    r = choose_num(1, 1)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c12_r1():
    # [R1/normal] Intervalo [8, 12] com vários pares: maior é 12
    r = choose_num(8, 12)
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c13_r1():
    # [R1/normal] Intervalo [3, 8]: maior par é 8
    r = choose_num(3, 8)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c14_r1():
    # [R1/normal] Intervalo [9, 10]: maior par é 10
    r = choose_num(9, 10)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c15_r1():
    # [R1/normal] x maior que y por um: [6, 5] intervalo vazio, retorna -1
    r = choose_num(6, 5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c17_r1():
    # [R1/fronteira] Fronteira: x = 2 e y = 3, maior par é 2
    r = choose_num(2, 3)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/fronteira] Fronteira: x = 3 e y = 4, maior par é 4
    r = choose_num(3, 4)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c19_r1():
    # [R1/fronteira] Fronteira: y = x - 1 (intervalo vazio mínimo), retorna -1
    r = choose_num(10, 9)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c20_r1():
    # [R1/fronteira] Fronteira: y = x com x par, retorna x
    r = choose_num(14, 14)
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c21_r1():
    # [R1/fronteira] Fronteira: y = x com x ímpar, retorna -1
    r = choose_num(15, 15)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c22_r1():
    # [R1/fronteira] Fronteira: y ímpar logo acima de um par, maior par é y-1
    r = choose_num(12, 13)
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c23_r1():
    # [R1/fronteira] Fronteira: x par e y = x+1 ímpar, retorna x
    r = choose_num(16, 17)
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c24_r1():
    # [R1/invalida] Entrada fora do domínio: x zero, a regra não define o comportamento (apenas usar para verificar execução)
    r = choose_num(0, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c25_r1():
    # [R1/normal] Intervalo grande [100, 101]: maior par é 100
    r = choose_num(100, 101)
    assert type(r).__name__ == 'int'
    assert r == 100
