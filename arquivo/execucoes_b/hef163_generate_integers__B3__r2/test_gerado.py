"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef163_generate_integers."""

import math

import pytest

from alvo import generate_integers


def test_c1_r1():
    # [R1/normal] intervalo crescente com dígitos pares (exemplo da docstring)
    r = generate_integers(2, 8)
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 6, 8]


def test_c2_r1():
    # [R1/normal] argumentos invertidos produzem o mesmo resultado (exemplo da docstring)
    r = generate_integers(8, 2)
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 6, 8]


def test_c3_r1():
    # [R1/normal] intervalo acima de 9 sem dígitos pares (exemplo da docstring)
    r = generate_integers(10, 14)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] intervalo que inclui apenas o dígito 0 e 1 ímpares, sem dígitos pares fora do zero
    r = generate_integers(1, 3)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c5_r1():
    # [R1/normal] intervalo de um único número par
    r = generate_integers(4, 4)
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c6_r1():
    # [R1/normal] intervalo de um único número ímpar
    r = generate_integers(5, 5)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/normal] intervalo que percorre dígitos pares de 1 a 6
    r = generate_integers(1, 6)
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 6]


def test_c8_r1():
    # [R1/normal] intervalo com dígitos 0 e 2 em faixa de dezenas
    r = generate_integers(0, 3)
    assert type(r).__name__ == 'list'
    assert r == [0, 2]


def test_c9_r1():
    # [R1/normal] intervalo invertido com início ímpar e fim par
    r = generate_integers(7, 4)
    assert type(r).__name__ == 'list'
    assert r == [4, 6]


def test_c10_r1():
    # [R1/normal] intervalo longo envolvendo dígitos entre 0 e 9
    r = generate_integers(0, 9)
    assert type(r).__name__ == 'list'
    assert r == [0, 2, 4, 6, 8]


def test_c11_r1():
    # [R1/fronteira] limite inferior 1 com fronteira superior 2 (par apenas no fim)
    r = generate_integers(1, 2)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c12_r1():
    # [R1/fronteira] fronteira em 9: intervalo que termina no último dígito simples
    r = generate_integers(8, 9)
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c13_r1():
    # [R1/fronteira] fronteira logo abaixo de 10 com par no início
    r = generate_integers(8, 10)
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c14_r1():
    # [R1/fronteira] fronteira em 11 a 13, sem dígito par dentro do intervalo
    r = generate_integers(11, 13)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] intervalo de zero a zero
    r = generate_integers(0, 0)
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c16_r1():
    # [R1/fronteira] intervalo de dois números iguais e pares
    r = generate_integers(2, 2)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c17_r1():
    # [R1/fronteira] fronteira com primeiro argumento par e segundo ímpar, ordem crescente
    r = generate_integers(6, 7)
    assert type(r).__name__ == 'list'
    assert r == [6]


def test_c18_r1():
    # [R1/fronteira] fronteira com primeiro argumento ímpar e segundo par, ordem decrescente
    r = generate_integers(9, 4)
    assert type(r).__name__ == 'list'
    assert r == [4, 6, 8]


def test_c21_r1():
    # [R1/invalida] argumento negativo em a; regras exigem inteiros positivos
    r = generate_integers(-2, 8)
    assert type(r).__name__ == 'list'
    assert r == [0, 2, 4, 6, 8]


def test_c23_r1():
    # [R1/invalida] argumento zero em a e b negativo; fora do domínio de inteiros positivos
    r = generate_integers(0, -3)
    assert type(r).__name__ == 'list'
    assert r == [0]
