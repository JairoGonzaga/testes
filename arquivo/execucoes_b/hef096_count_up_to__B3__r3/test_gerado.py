"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef096_count_up_to."""

import math

import pytest

from alvo import count_up_to


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=5 retorna os primos menores que 5
    r = count_up_to(5)
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: n=11 retorna os primos menores que 11
    r = count_up_to(11)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: n=20 retorna os primos menores que 20
    r = count_up_to(20)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19]


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: n=18 retorna os primos menores que 18
    r = count_up_to(18)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17]


def test_c5_r1():
    # [R1/fronteira] n=0 (limite inferior) deve retornar lista vazia
    r = count_up_to(0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/fronteira] n=1 (logo acima do zero) deve retornar lista vazia, pois nenhum primo é menor que 1
    r = count_up_to(1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/fronteira] n=2: nenhum primo é estritamente menor que 2, retorna lista vazia
    r = count_up_to(2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c8_r1():
    # [R1/fronteira] n=3: somente o primo 2 é menor que 3
    r = count_up_to(3)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c9_r1():
    # [R1/fronteira] n=4: primos menores que 4 são 2 e 3
    r = count_up_to(4)
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c10_r1():
    # [R1/fronteira] n=6 limite logo acima de um primo: primos menores que 6
    r = count_up_to(6)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5]


def test_c11_r1():
    # [R1/fronteira] n=7 (primo): o próprio 7 não entra, pois o resultado é estritamente menor que n
    r = count_up_to(7)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5]


def test_c12_r1():
    # [R1/fronteira] n=8: o primo 7 deve aparecer, logo acima do limite do primo 7
    r = count_up_to(8)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7]


def test_c13_r1():
    # [R1/fronteira] n=12: 11 é o último primo menor que 12
    r = count_up_to(12)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11]


def test_c14_r1():
    # [R1/fronteira] n=13 (primo): 13 não deve ser incluído
    r = count_up_to(13)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11]


def test_c15_r1():
    # [R1/fronteira] n=14: 13 deve ser incluído, logo acima do limite do primo 13
    r = count_up_to(14)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13]


def test_c16_r1():
    # [R1/normal] n=30 com vários primos, verificando ordem crescente e completude
    r = count_up_to(30)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def test_c17_r1():
    # [R1/normal] n=50, lista de primos mais longa
    r = count_up_to(50)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def test_c18_r1():
    # [R1/normal] n=100 para checar primos de dois dígitos e o último primo menor que 100
    r = count_up_to(100)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def test_c19_r1():
    # [R1/normal] n=9 (quadrado perfeito composto): primos menores que 9
    r = count_up_to(9)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7]


def test_c20_r1():
    # [R1/normal] n=25 (quadrado perfeito): primos menores que 25 não incluem 25 nem compostos
    r = count_up_to(25)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7, 11, 13, 17, 19, 23]


def test_c21_r1():
    # [R1/invalida] n negativo está fora do domínio (entrada é não negativa); a regra não define o comportamento
    r = count_up_to(-1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c22_r1():
    # [R1/normal] Chamada com n passado como argumento nomeado
    r = count_up_to(n=10)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5, 7]
