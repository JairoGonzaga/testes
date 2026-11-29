"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef113_odd_count."""

import math

import pytest

from alvo import odd_count


def test_c1_r1():
    # [R1/normal] Lista com um único elemento de 7 dígitos, todos ímpares exceto o 2, 4 e 6 (contagem de ímpares = 4)
    r = odd_count(['1234567'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 4n the str 4 ng 4 of the 4nput.']


def test_c2_r1():
    # [R1/normal] Duas strings: uma com um dígito ímpar e outra com oito dígitos ímpares; verifica a ordem e a substituição em cada elemento
    r = odd_count(['3', '11111111'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str 1 ng 1 of the 1nput.', 'the number of odd elements 8n the str 8 ng 8 of the 8nput.']


def test_c3_r1():
    # [R1/fronteira] Lista vazia: nenhuma string de entrada, portanto a saída deve ser lista vazia
    r = odd_count([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/fronteira] String com apenas um dígito par (0): contagem de ímpares igual a zero
    r = odd_count(['0'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str 0 ng 0 of the 0nput.']


def test_c5_r1():
    # [R1/fronteira] String com apenas um dígito ímpar (1): menor contagem positiva possível
    r = odd_count(['1'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str 1 ng 1 of the 1nput.']


def test_c6_r1():
    # [R1/fronteira] String com todos os dígitos pares (02468): contagem de ímpares igual a zero
    r = odd_count(['02468'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str 0 ng 0 of the 0nput.']


def test_c7_r1():
    # [R1/fronteira] String com todos os dígitos ímpares (13579): contagem igual ao comprimento da string
    r = odd_count(['13579'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 5n the str 5 ng 5 of the 5nput.']


def test_c8_r1():
    # [R1/fronteira] String de um único caractere ímpar com valor 9 (limite superior dos dígitos)
    r = odd_count(['9'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str 1 ng 1 of the 1nput.']


def test_c9_r1():
    # [R1/fronteira] String vazia como elemento da lista: sem dígitos, contagem de ímpares zero
    r = odd_count([''])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str 0 ng 0 of the 0nput.']


def test_c10_r1():
    # [R1/normal] Lista com três strings de tamanhos e paridades variados, verificando a preservação da ordem de entrada
    r = odd_count(['246', '135', '1020'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str 0 ng 0 of the 0nput.', 'the number of odd elements 3n the str 3 ng 3 of the 3nput.', 'the number of odd elements 1n the str 1 ng 1 of the 1nput.']


def test_c11_r1():
    # [R1/normal] Duas strings idênticas: a saída deve conter dois resultados iguais, um por elemento
    r = odd_count(['57', '57'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 2n the str 2 ng 2 of the 2nput.', 'the number of odd elements 2n the str 2 ng 2 of the 2nput.']


def test_c12_r1():
    # [R1/normal] String com dígitos repetidos e misturados (2 ímpares em 4 dígitos)
    r = odd_count(['2121'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 2n the str 2 ng 2 of the 2nput.']


def test_c13_r1():
    # [R1/normal] Lista com muitas strings curtas para verificar mapeamento um-para-um
    r = odd_count(['1', '2', '3', '4', '5'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str 1 ng 1 of the 1nput.', 'the number of odd elements 0n the str 0 ng 0 of the 0nput.', 'the number of odd elements 1n the str 1 ng 1 of the 1nput.', 'the number of odd elements 0n the str 0 ng 0 of the 0nput.', 'the number of odd elements 1n the str 1 ng 1 of the 1nput.']


def test_c14_r1():
    # [R1/fronteira] Contagem de dois dígitos ímpares em string com zeros à esquerda
    r = odd_count(['007'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str 1 ng 1 of the 1nput.']


def test_c15_r1():
    # [R1/normal] String longa de dígitos alternando pares e ímpares (10 caracteres, 5 ímpares)
    r = odd_count(['1234512345'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 6n the str 6 ng 6 of the 6nput.']


def test_c16_r1():
    # [R1/normal] Lista mista: uma string sem ímpares seguida de uma com ímpares, verificando independência entre elementos
    r = odd_count(['8', '79'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str 0 ng 0 of the 0nput.', 'the number of odd elements 2n the str 2 ng 2 of the 2nput.']


def test_c19_r1():
    # [R1/normal] Uma única string com dez ímpares, limite de contagem alto para conferência simples
    r = odd_count(['1111111111'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 10n the str 10 ng 10 of the 10nput.']


def test_c20_r1():
    # [R1/normal] Lista com quatro strings de tamanhos crescentes para verificar ordem e contagem por elemento
    r = odd_count(['5', '35', '357', '3579'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str 1 ng 1 of the 1nput.', 'the number of odd elements 2n the str 2 ng 2 of the 2nput.', 'the number of odd elements 3n the str 3 ng 3 of the 3nput.', 'the number of odd elements 4n the str 4 ng 4 of the 4nput.']
