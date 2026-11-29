"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef113_odd_count."""

import math

import pytest

from alvo import odd_count


def test_c1_r1():
    # [R1/normal] Lista com um único string de dígitos com 7 dígitos, sendo 4 ímpares (exemplo da docstring)
    r = odd_count(['1234567'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c2_r1():
    # [R1/normal] Duas strings: '3' (1 ímpar) e '11111111' (8 ímpares), exemplo da docstring
    r = odd_count(['3', '11111111'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 8n the str8ng 8 of the 8nput.']


def test_c3_r1():
    # [R1/normal] String com apenas dígitos pares: nenhum ímpar
    r = odd_count(['2468'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c4_r1():
    # [R1/normal] String com todos os dígitos ímpares de um único dígito
    r = odd_count(['5'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c5_r1():
    # [R1/normal] Única string com dígitos alternando par/ímpar
    r = odd_count(['1020304050'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 3n the str3ng 3 of the 3nput.']


def test_c6_r1():
    # [R1/normal] Lista com três strings de tamanhos variados
    r = odd_count(['13', '24', '97531'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 2n the str2ng 2 of the 2nput.', 'the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 5n the str5ng 5 of the 5nput.']


def test_c7_r1():
    # [R1/normal] Duas strings iguais produzem duas saídas idênticas e independentes
    r = odd_count(['111', '111'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 3n the str3ng 3 of the 3nput.', 'the number of odd elements 3n the str3ng 3 of the 3nput.']


def test_c8_r1():
    # [R1/normal] Preserva a ordem: strings com contagens diferentes em ordem inversa
    r = odd_count(['9', '2', '357'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 3n the str3ng 3 of the 3nput.']


def test_c9_r1():
    # [R1/normal] Zero é par: string '0' não tem ímpares
    r = odd_count(['0'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c10_r1():
    # [R1/normal] String com dígito repetido ímpar em posições diversas
    r = odd_count(['3131'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c11_r1():
    # [R1/fronteira] Lista vazia: nenhuma string, saída vazia
    r = odd_count([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] String de um único dígito ímpar (menor caso com ímpar)
    r = odd_count(['1'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c13_r1():
    # [R1/fronteira] String de um único dígito par (menor caso sem ímpar)
    r = odd_count(['8'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c14_r1():
    # [R1/fronteira] Lista com uma string vazia: sem dígitos, zero ímpares
    r = odd_count([''])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c15_r1():
    # [R1/fronteira] Limite entre ímpar e par: '9' (ímpar) versus '0' (par) na mesma lista
    r = odd_count(['9', '0'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c16_r1():
    # [R1/fronteira] Dígitos 1 e 2 na fronteira ímpar/par dentro da mesma string
    r = odd_count(['12'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c17_r1():
    # [R1/fronteira] Lista com string vazia misturada a string não vazia
    r = odd_count(['', '7'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c18_r1():
    # [R1/fronteira] Número de ímpares igual ao número de pares na string
    r = odd_count(['1122'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 2n the str2ng 2 of the 2nput.']


def test_c21_r1():
    # [R1/invalida] String com caractere não dígito, fora do domínio
    r = odd_count(['1a3'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 2n the str2ng 2 of the 2nput.']
