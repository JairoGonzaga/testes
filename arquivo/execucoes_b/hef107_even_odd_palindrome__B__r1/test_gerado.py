"""Testes gerados pela condição B (agente) para hef107_even_odd_palindrome."""

import math

import pytest

from alvo import even_odd_palindrome


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: n=3 deve retornar (1, 2) — palíndromos 1, 2, 3 (1 par, 2 ímpares)
    assert even_odd_palindrome(3) == [1, 2]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: n=12 deve retornar (4, 6) — palíndromos 1..9 e 11 (4 pares, 6 ímpares)
    assert even_odd_palindrome(12) == [4, 6]


def test_c3_r1():
    # [R1/fronteira] Menor valor válido n=1: único palíndromo é 1 (ímpar), resultado (0, 1)
    assert even_odd_palindrome(1) == [0, 1]


def test_c4_r1():
    # [R1/fronteira] n=2 inclui o primeiro palíndromo par (2): palíndromos 1, 2 resultam em (1, 1)
    assert even_odd_palindrome(2) == [1, 1]


def test_c5_r1():
    # [R1/fronteira] n=9 inclui todos os palíndromos de um dígito 1..9: 4 pares e 5 ímpares
    assert even_odd_palindrome(9) == [4, 5]


def test_c6_r1():
    # [R1/fronteira] n=10 não adiciona palíndromo novo (10 não é palíndromo), resultado igual ao de n=9: (4, 5)
    assert even_odd_palindrome(10) == [4, 5]


def test_c7_r1():
    # [R1/fronteira] n=11 inclui o palíndromo 11 (ímpar): resultado (4, 6)
    assert even_odd_palindrome(11) == [4, 6]


def test_c8_r1():
    # [R1/fronteira] Limite superior da especificação n=1000 (10^3): deve executar e retornar a contagem de palíndromos até 1000 (9 de um dígito + 9 de dois dígitos + 90 de três dígitos = 108 palíndromos; pares: 4+4+... )
    assert even_odd_palindrome(1000) == [63, 45]


def test_c9_r1():
    # [R1/invalida] n=0 está fora do intervalo 1 <= n <= 10^3 definido pela Note 1; a função não deve aceitar a entrada
    with pytest.raises(ValueError):
        even_odd_palindrome(0)


def test_c10_r1():
    # [R1/invalida] n negativo está fora do intervalo válido (Note 1)
    with pytest.raises(ValueError):
        even_odd_palindrome(-5)


def test_c11_r1():
    # [R1/invalida] n=1001 está acima do limite superior 10^3 (Note 1)
    with pytest.raises(ValueError):
        even_odd_palindrome(1001)
