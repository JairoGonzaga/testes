"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef096_count_up_to."""

import math

import pytest

from alvo import count_up_to


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: primos menores que 5
    r = count_up_to(5)
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: primos menores que 11
    r = count_up_to(11)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: primos menores que 20
    r = count_up_to(20)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: primos menores que 18
    r = count_up_to(18)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17]


def test_c5_r1():
    # [R1/fronteira] n=0 retorna lista vazia (limite inferior)
    r = count_up_to(0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/fronteira] n=1 retorna lista vazia (nenhum primo < 1)
    r = count_up_to(1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/fronteira] n=2 retorna lista vazia, pois 2 não é menor que 2
    r = count_up_to(2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c8_r1():
    # [R1/fronteira] n=3 retorna [2], primo logo abaixo do limite
    r = count_up_to(3)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c9_r1():
    # [R1/fronteira] n=4 retorna [2,3]
    r = count_up_to(4)
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c10_r1():
    # [R1/fronteira] n=6 retorna [2,3,5]
    r = count_up_to(6)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5]


def test_c11_r1():
    # [R1/fronteira] n=7 retorna [2,3,5], 7 excluído por ser igual a n
    r = count_up_to(7)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5]


def test_c12_r1():
    # [R1/fronteira] n=8 retorna [2,3,5,7], inclui 7 logo abaixo de 8
    r = count_up_to(8)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7]


def test_c13_r1():
    # [R1/fronteira] n=10 retorna [2,3,5,7]
    r = count_up_to(10)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7]


def test_c14_r1():
    # [R1/fronteira] n=12 retorna [2,3,5,7,11], 11 incluído logo abaixo de 12
    r = count_up_to(12)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11]


def test_c15_r1():
    # [R1/fronteira] n=13 retorna [2,3,5,7,11], 13 excluído por ser igual a n
    r = count_up_to(13)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11]


def test_c16_r1():
    # [R1/fronteira] n=14 retorna lista incluindo 13
    r = count_up_to(14)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13]


def test_c17_r1():
    # [R1/normal] n=15 incluindo composto 9 e 15 não incluído
    r = count_up_to(15)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13]


def test_c18_r1():
    # [R1/normal] n=25 com quadrados perfeitos compostos (4, 9, 16) excluídos
    r = count_up_to(25)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23]


def test_c19_r1():
    # [R1/normal] n=30 com múltiplos de primos excluídos
    r = count_up_to(30)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def test_c20_r1():
    # [R1/normal] n=50 retorna todos os primos abaixo de 50
    r = count_up_to(50)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def test_c21_r1():
    # [R1/normal] n=100 retorna os 25 primos abaixo de 100
    r = count_up_to(100)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def test_c22_r1():
    # [R1/fronteira] n=23 retorna primos até 19, 23 excluído por ser igual a n
    r = count_up_to(23)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19]


def test_c23_r1():
    # [R1/normal] n=29, último primo antes de 30 é 23
    r = count_up_to(29)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23]


def test_c24_r1():
    # [R1/normal] n=40, verificação de primos intermediários como 37
    r = count_up_to(40)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]


def test_c25_r1():
    # [R1/invalida] n negativo, fora do domínio não-negativo definido pela regra
    r = count_up_to(-1)
    assert type(r).__name__ == 'list'
    assert r == []
