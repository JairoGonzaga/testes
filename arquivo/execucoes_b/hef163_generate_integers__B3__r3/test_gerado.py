"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef163_generate_integers."""

import math

import pytest

from alvo import generate_integers


def test_c1_r1():
    # [R1/normal] Intervalo crescente básico com dígitos pares 2,4,6,8
    r = generate_integers(2, 8)
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 6, 8]


def test_c2_r1():
    # [R1/normal] Ordem invertida (a > b) deve produzir o mesmo resultado em ordem crescente
    r = generate_integers(8, 2)
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 6, 8]


def test_c3_r1():
    # [R1/normal] Intervalo além de 10 sem dígitos pares de um dígito resulta em lista vazia
    r = generate_integers(10, 14)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Intervalo de um único inteiro par (dígito par) deve retornar esse dígito
    r = generate_integers(4, 4)
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c5_r1():
    # [R1/normal] Intervalo de um único inteiro ímpar deve retornar lista vazia
    r = generate_integers(5, 5)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/normal] Intervalo contendo apenas dígitos ímpares (1 a 3) retorna lista vazia
    r = generate_integers(1, 3)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c7_r1():
    # [R1/normal] Intervalo 1 a 10 deve incluir somente os dígitos pares 2,4,6,8
    r = generate_integers(1, 10)
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 6, 8]


def test_c8_r1():
    # [R1/normal] Intervalo 2 a 2 com dígito par único
    r = generate_integers(2, 2)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c9_r1():
    # [R1/normal] Intervalo 8 a 8 com dígito par único no limite superior de dígitos
    r = generate_integers(8, 8)
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c10_r1():
    # [R1/normal] Intervalo 3 a 7 deve retornar 4 e 6
    r = generate_integers(3, 7)
    assert type(r).__name__ == 'list'
    assert r == [4, 6]


def test_c11_r1():
    # [R1/normal] Intervalo 7 a 3 (invertido) deve retornar 4 e 6 em ordem crescente
    r = generate_integers(7, 3)
    assert type(r).__name__ == 'list'
    assert r == [4, 6]


def test_c12_r1():
    # [R1/fronteira] Limite inferior: a = 1 e b = 2 deve retornar apenas o dígito 2
    r = generate_integers(1, 2)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c13_r1():
    # [R1/fronteira] Limite superior: a = 9 e b = 9 (ímpar, logo lista vazia)
    r = generate_integers(9, 9)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Logo abaixo do limite superior de dígitos: intervalo 8 a 9 deve retornar apenas 8
    r = generate_integers(8, 9)
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c15_r1():
    # [R1/fronteira] Logo acima do limite inferior: intervalo 2 a 3 deve retornar apenas 2
    r = generate_integers(2, 3)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c16_r1():
    # [R1/fronteira] Cruzando a fronteira de dezenas: 9 a 11 não contém dígitos pares de um dígito
    r = generate_integers(9, 11)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c17_r1():
    # [R1/fronteira] Intervalo 0 a 4 incluindo zero como limite inferior
    r = generate_integers(0, 4)
    assert type(r).__name__ == 'list'
    assert r == [2, 4]


def test_c18_r1():
    # [R1/fronteira] Intervalo 1 a 1 com inteiro ímpar mínimo
    r = generate_integers(1, 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c19_r1():
    # [R1/normal] Intervalo amplo 1 a 20 deve retornar apenas os dígitos pares de um algarismo: 2,4,6,8
    r = generate_integers(1, 20)
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 6, 8]


def test_c20_r1():
    # [R1/normal] Intervalo 20 a 1 (invertido e amplo) deve retornar 2,4,6,8
    r = generate_integers(20, 1)
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 6, 8]


def test_c21_r1():
    # [R1/normal] Intervalo 4 a 6 deve retornar 4 e 6
    r = generate_integers(4, 6)
    assert type(r).__name__ == 'list'
    assert r == [4, 6]


def test_c22_r1():
    # [R1/normal] Intervalo 5 a 9 deve retornar apenas 6 e 8
    r = generate_integers(5, 9)
    assert type(r).__name__ == 'list'
    assert r == [6, 8]


def test_c23_r1():
    # [R1/invalida] Entrada não inteira (float) para a: comportamento não definido pelas regras, mantido apenas como entrada fora do domínio
    r = generate_integers(2.5, 8)
    assert type(r).__name__ == 'list'
    assert r == [4, 6, 8]


def test_c24_r1():
    # [R1/invalida] Entrada negativa para a: fora do domínio de inteiros positivos
    r = generate_integers(-2, 8)
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 6, 8]
