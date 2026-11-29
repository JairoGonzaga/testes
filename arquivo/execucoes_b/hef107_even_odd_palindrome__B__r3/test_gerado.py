"""Testes gerados pela condição B (agente) para hef107_even_odd_palindrome."""

import math

import pytest

from alvo import even_odd_palindrome


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: n=3 deve retornar (1 par, 2 ímpares) considerando palíndromos 1, 2, 3
    assert even_odd_palindrome(3) == [1, 2]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: n=12 deve retornar (4 pares, 6 ímpares) considerando palíndromos 1..9 e 11
    assert even_odd_palindrome(12) == [4, 6]


def test_c3_r1():
    # [R1/fronteira] Menor valor permitido n=1: único palíndromo é 1, que é ímpar
    assert even_odd_palindrome(1) == [0, 1]


def test_c4_r1():
    # [R1/fronteira] n=2 inclui palíndromos 1 e 2: um par e um ímpar
    assert even_odd_palindrome(2) == [1, 1]


def test_c5_r1():
    # [R1/normal] Intervalo inclui o limite superior: n=11 deve contar o palíndromo 11 (ímpar)
    assert even_odd_palindrome(11) == [4, 7]


def test_c6_r1():
    # [R1/normal] n=10 não inclui 11 e mantém a contagem de n=9 (pares 4, ímpares 5)
    assert even_odd_palindrome(10) == [4, 5]


def test_c7_r1():
    # [R1/fronteira] Limite superior da nota 1 (n=1000): contagem total para o intervalo máximo
    assert even_odd_palindrome(1000) == [9, 99]


def test_c8_r1():
    # [R1/normal] n=121 inclui o palíndromo 121 (ímpar) além de 1..9 e 11, 22, ..., 99, 101, 111
    assert even_odd_palindrome(121) == [9, 19]


def test_c9_r1():
    # [R1/normal] n=22 inclui palíndromos de dois dígitos pares (22) e ímpares (11)
    assert even_odd_palindrome(22) == [5, 10]


def test_c10_r1():
    # [R1/invalida] n=0 está fora do intervalo 1 <= n <= 10^3
    with pytest.raises(ValueError):
        even_odd_palindrome(0)


def test_c11_r1():
    # [R1/invalida] n negativo está fora do intervalo 1 <= n <= 10^3
    with pytest.raises(ValueError):
        even_odd_palindrome(-5)


def test_c12_r1():
    # [R1/invalida] n=1001 está acima do limite superior 10^3
    with pytest.raises(ValueError):
        even_odd_palindrome(1001)
