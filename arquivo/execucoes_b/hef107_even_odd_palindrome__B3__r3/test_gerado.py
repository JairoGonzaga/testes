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
    # [R1/fronteira] Menor valor válido n=1: apenas o palíndromo 1, ímpar
    r = even_odd_palindrome(1)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c4_r1():
    # [R1/fronteira] n=2: palíndromos 1 e 2, um par e um ímpar
    r = even_odd_palindrome(2)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 1)


def test_c5_r1():
    # [R1/fronteira] n=9: primeiro limite antes do primeiro palíndromo de dois dígitos
    r = even_odd_palindrome(9)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 5)


def test_c6_r1():
    # [R1/fronteira] n=10: 10 não é palíndromo, resultado deve ser igual ao de n=9
    r = even_odd_palindrome(10)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 5)


def test_c7_r1():
    # [R1/fronteira] n=11: inclui o primeiro palíndromo de dois dígitos, 11 (ímpar)
    r = even_odd_palindrome(11)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 6)


def test_c8_r1():
    # [R1/fronteira] n=13: 11 incluído, 12 não é palíndromo
    r = even_odd_palindrome(13)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 6)


def test_c9_r1():
    # [R1/fronteira] n=22: inclui 22, palíndromo par de dois dígitos
    r = even_odd_palindrome(22)
    assert type(r).__name__ == 'tuple'
    assert r == (5, 6)


def test_c10_r1():
    # [R1/fronteira] n=99: último palíndromo de dois dígitos incluído
    r = even_odd_palindrome(99)
    assert type(r).__name__ == 'tuple'
    assert r == (8, 10)


def test_c11_r1():
    # [R1/fronteira] n=100: 100 não é palíndromo, resultado igual ao de n=99
    r = even_odd_palindrome(100)
    assert type(r).__name__ == 'tuple'
    assert r == (8, 10)


def test_c12_r1():
    # [R1/fronteira] n=101: primeiro palíndromo de três dígitos incluído
    r = even_odd_palindrome(101)
    assert type(r).__name__ == 'tuple'
    assert r == (8, 11)


def test_c13_r1():
    # [R1/fronteira] n=121: palíndromo de três dígitos ímpar no limite superior
    r = even_odd_palindrome(121)
    assert type(r).__name__ == 'tuple'
    assert r == (8, 13)


def test_c14_r1():
    # [R1/normal] n=50: intervalo com palíndromos de um, dois dígitos, pares e ímpares misturados
    r = even_odd_palindrome(50)
    assert type(r).__name__ == 'tuple'
    assert r == (6, 7)


def test_c15_r1():
    # [R1/normal] n=7: apenas dígitos simples, todos palíndromos, sendo 3 pares e 4 ímpares
    r = even_odd_palindrome(7)
    assert type(r).__name__ == 'tuple'
    assert r == (3, 4)


def test_c16_r1():
    # [R1/fronteira] n=1000: limite superior da especificação, verifica que o intervalo inteiro é tratado
    r = even_odd_palindrome(1000)
    assert type(r).__name__ == 'tuple'
    assert r == (48, 60)


def test_c17_r1():
    # [R1/fronteira] n=999: limite superior imediatamente abaixo de 1000
    r = even_odd_palindrome(999)
    assert type(r).__name__ == 'tuple'
    assert r == (48, 60)


def test_c18_r1():
    # [R1/normal] n=20: palíndromos até 20 incluindo 11 e 22 fora do intervalo
    r = even_odd_palindrome(20)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 6)


def test_c19_r1():
    # [R1/normal] n=200: intervalo com centenas, verifica contagem de palíndromos de três dígitos pares e ímpares
    r = even_odd_palindrome(200)
    assert type(r).__name__ == 'tuple'
    assert r == (8, 20)


def test_c20_r1():
    # [R1/invalida] n=0 está fora do intervalo 1 <= n <= 10^3 definido pela Note 1
    r = even_odd_palindrome(0)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 0)


def test_c21_r1():
    # [R1/invalida] n negativo está fora do domínio positivo da especificação
    r = even_odd_palindrome(-5)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 0)


def test_c22_r1():
    # [R1/invalida] n=1001 está acima do limite superior 10^3 da Note 1
    r = even_odd_palindrome(1001)
    assert type(r).__name__ == 'tuple'
    assert r == (48, 61)
