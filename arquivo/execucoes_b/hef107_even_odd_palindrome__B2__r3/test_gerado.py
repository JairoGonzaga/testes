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
    # [R1/fronteira] Menor valor permitido n=1: apenas o palíndromo 1 (ímpar)
    assert even_odd_palindrome(1) == (0, 1)


def test_c4_r1():
    # [R1/normal] n=2: palíndromos 1 e 2, um par e um ímpar
    assert even_odd_palindrome(2) == (1, 1)


def test_c5_r1():
    # [R1/fronteira] n=9: último palíndromo de um dígito incluído, sem palíndromos de dois dígitos
    assert even_odd_palindrome(9) == (4, 5)


def test_c6_r1():
    # [R1/fronteira] n=10: 11 ainda não está no intervalo, portanto o resultado é igual ao de n=9
    assert even_odd_palindrome(10) == (4, 5)


def test_c7_r1():
    # [R1/fronteira] n=11: o palíndromo 11 (ímpar) passa a ser contado
    assert even_odd_palindrome(11) == (4, 6)


def test_c8_r1():
    # [R1/normal] n=4: palíndromos 1,2,3,4 com dois pares e dois ímpares
    assert even_odd_palindrome(4) == (2, 2)


def test_c9_r1():
    # [R1/normal] n=5: palíndromos 1..5 com dois pares e três ímpares
    assert even_odd_palindrome(5) == (2, 3)


def test_c10_r1():
    # [R1/normal] n=6: palíndromos 1..6 com três pares e três ímpares
    assert even_odd_palindrome(6) == (3, 3)


def test_c11_r1():
    # [R1/normal] n=7: palíndromos 1..7 com três pares e quatro ímpares
    assert even_odd_palindrome(7) == (3, 4)


def test_c12_r1():
    # [R1/normal] n=8: palíndromos 1..8 com quatro pares e quatro ímpares
    assert even_odd_palindrome(8) == (4, 4)


def test_c13_r1():
    # [R1/fronteira] n=19: 11 é o único palíndromo de dois dígitos até 19 (além de 1..9), resultado (4, 6)
    assert even_odd_palindrome(19) == (4, 6)


def test_c14_r1():
    # [R1/fronteira] n=20: 22 ainda fora do intervalo; resultado (5, 6) pois 2 entra como par
    assert even_odd_palindrome(20) == (5, 6)


def test_c15_r1():
    # [R1/fronteira] n=22: inclui 22 (par) como palíndromo
    assert even_odd_palindrome(22) == (5, 6)


def test_c16_r1():
    # [R1/normal] n=100: palíndromos de 1 a 100 (9 de um dígito, 9 de dois dígitos e 100 não é palíndromo)
    assert even_odd_palindrome(100) == (9, 9)


def test_c17_r1():
    # [R1/fronteira] n=101: inclui o palíndromo de três dígitos 101 (ímpar)
    assert even_odd_palindrome(101) == (9, 10)


def test_c18_r1():
    # [R1/normal] n=1000 (limite superior): contagem total de palíndromos até 1000
    assert even_odd_palindrome(1000) == (94, 99)


def test_c19_r1():
    # [R1/fronteira] n=999: último palíndromo de três dígitos é 999 (ímpar), sem o 1000
    assert even_odd_palindrome(999) == (94, 99)


def test_c20_r1():
    # [R1/normal] n=50: contagem de palíndromos de 1 a 50
    assert even_odd_palindrome(50) == (7, 9)


def test_c21_r1():
    # [R1/invalida] n=0 está fora do intervalo 1 <= n <= 10^3
    with pytest.raises(ValueError):
        even_odd_palindrome(0)


def test_c22_r1():
    # [R1/invalida] n negativo está fora do intervalo permitido
    with pytest.raises(ValueError):
        even_odd_palindrome(-5)


def test_c23_r1():
    # [R1/invalida] n=1001 excede o limite superior 10^3
    with pytest.raises(ValueError):
        even_odd_palindrome(1001)
