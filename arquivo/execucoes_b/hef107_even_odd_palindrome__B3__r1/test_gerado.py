"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef107_even_odd_palindrome."""

import math

import pytest

from alvo import even_odd_palindrome


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: n=3 deve retornar (1, 2)
    r = even_odd_palindrome(3)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 2)


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: n=12 deve retornar (4, 6)
    r = even_odd_palindrome(12)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 6)


def test_c3_r1():
    # [R1/fronteira] Menor valor permitido n=1: apenas o palíndromo 1 (ímpar)
    r = even_odd_palindrome(1)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c4_r1():
    # [R1/fronteira] n=2: palíndromos 1 e 2, um par e um ímpar
    r = even_odd_palindrome(2)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 1)


def test_c5_r1():
    # [R1/fronteira] n=9: primeiro intervalo de dígitos simples, todos os palíndromos de 1 a 9
    r = even_odd_palindrome(9)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 5)


def test_c6_r1():
    # [R1/fronteira] n=10: sem palíndromo de dois dígitos ainda (10 não é palíndromo), mesmo resultado que n=9
    r = even_odd_palindrome(10)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 5)


def test_c7_r1():
    # [R1/fronteira] n=11: inclui o primeiro palíndromo de dois dígitos, 11 (ímpar)
    r = even_odd_palindrome(11)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 6)


def test_c8_r1():
    # [R1/fronteira] n=99: último palíndromo de dois dígitos incluído
    r = even_odd_palindrome(99)
    assert type(r).__name__ == 'tuple'
    assert r == (8, 10)


def test_c9_r1():
    # [R1/fronteira] n=100: palíndromo de três dígitos 101 ainda fora do intervalo
    r = even_odd_palindrome(100)
    assert type(r).__name__ == 'tuple'
    assert r == (8, 10)


def test_c10_r1():
    # [R1/fronteira] n=101: primeiro palíndromo de três dígitos incluído (ímpar)
    r = even_odd_palindrome(101)
    assert type(r).__name__ == 'tuple'
    assert r == (8, 11)


def test_c11_r1():
    # [R1/normal] n=20: palíndromos até 20 incluem 1..9 e 11
    r = even_odd_palindrome(20)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 6)


def test_c12_r1():
    # [R1/normal] n=22: inclui o palíndromo par 22 no limite superior
    r = even_odd_palindrome(22)
    assert type(r).__name__ == 'tuple'
    assert r == (5, 6)


def test_c13_r1():
    # [R1/normal] n=50: vários palíndromos de dois dígitos misturando pares e ímpares
    r = even_odd_palindrome(50)
    assert type(r).__name__ == 'tuple'
    assert r == (6, 7)


def test_c14_r1():
    # [R1/normal] n=6: apenas palíndromos de um dígito, verificação de contagem par/ímpar
    r = even_odd_palindrome(6)
    assert type(r).__name__ == 'tuple'
    assert r == (3, 3)


def test_c15_r1():
    # [R1/normal] n=40: intervalo intermediário com palíndromos de dois dígitos
    r = even_odd_palindrome(40)
    assert type(r).__name__ == 'tuple'
    assert r == (5, 7)


def test_c16_r1():
    # [R1/normal] n=111: inclui palíndromos de três dígitos ímpares como 101 e 111
    r = even_odd_palindrome(111)
    assert type(r).__name__ == 'tuple'
    assert r == (8, 12)


def test_c17_r1():
    # [R1/normal] n=200: palíndromos de três dígitos com dezenas variadas
    r = even_odd_palindrome(200)
    assert type(r).__name__ == 'tuple'
    assert r == (8, 20)


def test_c18_r1():
    # [R1/normal] n=1000: limite superior da regra de entrada, deve executar sem erro
    r = even_odd_palindrome(1000)
    assert type(r).__name__ == 'tuple'
    assert r == (48, 60)


def test_c19_r1():
    # [R1/fronteira] n=999: limite imediatamente abaixo do máximo permitido
    r = even_odd_palindrome(999)
    assert type(r).__name__ == 'tuple'
    assert r == (48, 60)


def test_c20_r1():
    # [R1/invalida] n=0 está abaixo do mínimo (1 <= n); comportamento não definido nas regras, apenas verifica entrada fora do domínio
    r = even_odd_palindrome(0)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 0)


def test_c21_r1():
    # [R1/invalida] n negativo está fora do domínio de inteiros positivos
    r = even_odd_palindrome(-5)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 0)


def test_c22_r1():
    # [R1/invalida] n acima do máximo 10^3 (1001) fora do domínio especificado
    r = even_odd_palindrome(1001)
    assert type(r).__name__ == 'tuple'
    assert r == (48, 61)
