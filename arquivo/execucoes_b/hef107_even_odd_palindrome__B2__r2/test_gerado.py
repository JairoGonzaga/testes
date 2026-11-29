"""Testes gerados pela condição B2 (agente v2) para hef107_even_odd_palindrome."""

import math

import pytest

from alvo import even_odd_palindrome


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: n=3 deve retornar (1 par, 2 ímpares)
    assert even_odd_palindrome(3) == (1, 2)


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: n=12 deve retornar (4 pares, 6 ímpares)
    assert even_odd_palindrome(12) == (4, 6)


def test_c3_r1():
    # [R1/fronteira] Menor valor permitido n=1: único palíndromo é 1 (ímpar)
    assert even_odd_palindrome(1) == (0, 1)


def test_c4_r1():
    # [R1/fronteira] n=2: palíndromos 1 e 2, um par e um ímpar
    assert even_odd_palindrome(2) == (1, 1)


def test_c5_r1():
    # [R1/normal] n=9: palíndromos 1..9, quatro pares (2,4,6,8) e cinco ímpares
    assert even_odd_palindrome(9) == (4, 5)


def test_c6_r1():
    # [R1/normal] n=10: palíndromos 1..9 apenas (10 não é palíndromo), 4 pares e 5 ímpares
    assert even_odd_palindrome(10) == (4, 5)


def test_c7_r1():
    # [R1/fronteira] n=11: inclui 11 (palíndromo ímpar) além de 1..9; resultado 4 pares e 6 ímpares
    assert even_odd_palindrome(11) == (4, 6)


def test_c8_r1():
    # [R1/normal] n=8: palíndromos 1..8, quatro pares e quatro ímpares
    assert even_odd_palindrome(8) == (4, 4)


def test_c9_r1():
    # [R1/normal] n=20: palíndromos 1..9 e 11 (pares: 2,4,6,8; ímpares: 1,3,5,7,9,11), 22 não entra no intervalo
    assert even_odd_palindrome(20) == (4, 6)


def test_c10_r1():
    # [R1/normal] n=22: inclui 22 (palíndromo par); pares: 2,4,6,8,22; ímpares: 1,3,5,7,9,11
    assert even_odd_palindrome(22) == (5, 6)


def test_c11_r1():
    # [R1/normal] n=100: palíndromos de 1 a 99 (9 de um dígito + 9 de dois dígitos: 11,22,...,99) = 18 palíndromos; 9 pares e 9 ímpares, mais 100 não é palíndromo
    assert even_odd_palindrome(100) == (9, 9)


def test_c12_r1():
    # [R1/fronteira] n=101: inclui 101 (palíndromo ímpar) além dos de 1 a 100; total pares 9, ímpares 10
    assert even_odd_palindrome(101) == (9, 10)


def test_c13_r1():
    # [R1/fronteira] Limite superior n=1000: palíndromos até 999 com contagem exata de pares e ímpares
    assert even_odd_palindrome(1000) == (40, 50)


def test_c14_r1():
    # [R1/normal] n=1000 deve retornar tupla com número de pares e ímpares que somam a quantidade de palíndromos em [1,1000] (49 palíndromos até 999, sem 1000)
    assert even_odd_palindrome(1000) == (40, 50)


def test_c15_r1():
    # [R1/normal] n=5: palíndromos 1..5, dois pares (2,4) e três ímpares (1,3,5)
    assert even_odd_palindrome(5) == (2, 3)


def test_c16_r1():
    # [R1/normal] n=6: palíndromos 1..6, três pares e três ímpares
    assert even_odd_palindrome(6) == (3, 3)


def test_c17_r1():
    # [R1/normal] n=50: palíndromos 1..9 e 11,22,33,44; pares: 2,4,6,8,22,44 (6); ímpares: 1,3,5,7,9,11,33 (7)
    assert even_odd_palindrome(50) == (6, 7)


def test_c18_r1():
    # [R1/normal] Retorno deve ser uma tupla (tipo), conforme 'returned tuple' na especificação
    assert even_odd_palindrome(3) == (1, 2)


def test_c19_r1():
    # [R1/invalida] n=0 está fora do intervalo 1 <= n <= 10^3 (entrada inválida pela nota 1)
    with pytest.raises(ValueError):
        even_odd_palindrome(0)


def test_c20_r1():
    # [R1/invalida] n=-1 negativo, fora do intervalo permitido
    with pytest.raises(ValueError):
        even_odd_palindrome(-1)


def test_c21_r1():
    # [R1/invalida] n=1001 acima do limite superior 10^3
    with pytest.raises(ValueError):
        even_odd_palindrome(1001)


def test_c22_r1():
    # [R1/invalida] n=10**30 muito acima do limite superior 10^3
    with pytest.raises(ValueError):
        even_odd_palindrome(10**30)
