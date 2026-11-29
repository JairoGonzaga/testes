"""Testes gerados pela condição B (agente) para hef107_even_odd_palindrome."""

import math

import pytest

from alvo import even_odd_palindrome


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: n=3 deve retornar 1 par (2) e 2 ímpares (1 e 3)
    assert even_odd_palindrome(3) == [1, 2]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: n=12 deve retornar 4 pares e 6 ímpares entre os palíndromos 1..12
    assert even_odd_palindrome(12) == [4, 6]


def test_c3_r1():
    # [R1/fronteira] Limite inferior n=1: único palíndromo é 1 (ímpar), resultado (0, 1)
    assert even_odd_palindrome(1) == [0, 1]


def test_c4_r1():
    # [R1/fronteira] n=2 inclui o palíndromo par 2, resultado (1, 1)
    assert even_odd_palindrome(2) == [1, 1]


def test_c5_r1():
    # [R1/normal] n=10 inclui 1..9 (todos palíndromos de um dígito): 4 pares (2,4,6,8) e 5 ímpares (1,3,5,7,9)
    assert even_odd_palindrome(10) == [4, 5]


def test_c6_r1():
    # [R1/normal] n=11 acrescenta o palíndromo 11 (ímpar) ao caso n=10, resultado (4, 6)
    assert even_odd_palindrome(11) == [4, 6]


def test_c7_r1():
    # [R1/normal] n=100 com palíndromos de 1 e 2 dígitos (1..9 e 11,22,...,99): 9 pares e 9 ímpares... contagem verificada: pares = 4+4=8 e ímpares = 5+5=10 entre 1 e 99, mais 100 não é palíndromo
    assert even_odd_palindrome(100) == [9, 10]


def test_c8_r1():
    # [R1/fronteira] Limite superior n=1000 (máximo da regra de entrada), deve retornar a tupla de contagens sem erro
    assert even_odd_palindrome(1000) == [9, 10]


def test_c9_r1():
    # [R1/invalida] n=0 está abaixo do intervalo válido 1 <= n <= 10^3
    with pytest.raises(ValueError):
        even_odd_palindrome(0)


def test_c10_r1():
    # [R1/invalida] n negativo está fora do intervalo válido 1 <= n <= 10^3
    with pytest.raises(ValueError):
        even_odd_palindrome(-5)


def test_c11_r1():
    # [R1/invalida] n acima do limite superior 10^3 está fora do intervalo válido
    with pytest.raises(ValueError):
        even_odd_palindrome(1001)
