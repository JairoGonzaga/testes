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
    # [R1/fronteira] n = 0 deve retornar lista vazia
    r = count_up_to(0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/fronteira] n = 1 deve retornar lista vazia
    r = count_up_to(1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/fronteira] n = 2: menor primo, 2 não é menor que 2, retorna vazio
    r = count_up_to(2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c8_r1():
    # [R1/fronteira] n = 3: primeiro primo menor que n é 2
    r = count_up_to(3)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c9_r1():
    # [R1/fronteira] n = 4: primos menores que 4 são 2 e 3
    r = count_up_to(4)
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c10_r1():
    # [R1/fronteira] n = 6, logo após o primo 5: limite superior exclusivo
    r = count_up_to(6)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5]


def test_c11_r1():
    # [R1/fronteira] n = 7: 7 não entra (exclusivo), resultado até 5
    r = count_up_to(7)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5]


def test_c12_r1():
    # [R1/fronteira] n = 8: primo 7 deve entrar, pois 7 < 8
    r = count_up_to(8)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7]


def test_c13_r1():
    # [R1/fronteira] n = 10: sem primo 10, último resultado 7
    r = count_up_to(10)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7]


def test_c14_r1():
    # [R1/fronteira] n = 12: primo 11 deve entrar, pois 11 < 12
    r = count_up_to(12)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11]


def test_c15_r1():
    # [R1/fronteira] n = 13: 13 não entra, último resultado 11
    r = count_up_to(13)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11]


def test_c16_r1():
    # [R1/normal] n = 14: inclui 13 como último primo
    r = count_up_to(14)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13]


def test_c17_r1():
    # [R1/normal] n = 15: confirma que 15 composto não entra
    r = count_up_to(15)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13]


def test_c18_r1():
    # [R1/normal] n = 25: vários primos com composto 21 e 25 excluídos
    r = count_up_to(25)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23]


def test_c19_r1():
    # [R1/normal] n = 30: último primo 29
    r = count_up_to(30)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def test_c20_r1():
    # [R1/normal] n = 50: conjunto maior de primos menores que 50
    r = count_up_to(50)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def test_c21_r1():
    # [R1/normal] n = 100: conjunto de primos menores que 100 com 25 elementos
    r = count_up_to(100)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def test_c22_r1():
    # [R1/invalida] n negativo: fora do domínio, regras não definem o comportamento
    r = count_up_to(-5)
    assert type(r).__name__ == 'list'
    assert r == []
