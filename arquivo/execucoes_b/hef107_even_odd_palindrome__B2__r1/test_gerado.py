"""Testes gerados pela condição B2 (agente v2) para hef107_even_odd_palindrome."""

import math

import pytest

from alvo import even_odd_palindrome


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: n=3 deve devolver (1 par, 2 ímpares) — palíndromos 1,2,3
    assert even_odd_palindrome(3) == (1, 2)


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: n=12 deve devolver (4, 6) — palíndromos 1..9 e 11
    assert even_odd_palindrome(12) == (4, 6)


def test_c3_r1():
    # [R1/fronteira] Menor valor permitido n=1: único palíndromo é 1 (ímpar)
    assert even_odd_palindrome(1) == (0, 1)


def test_c4_r1():
    # [R1/fronteira] n=2: palíndromos 1 e 2 -> um par e um ímpar
    assert even_odd_palindrome(2) == (1, 1)


def test_c5_r1():
    # [R1/normal] n=9: palíndromos 1..9 -> 4 pares (2,4,6,8) e 5 ímpares
    assert even_odd_palindrome(9) == (4, 5)


def test_c6_r1():
    # [R1/fronteira] n=10: 10 não é palíndromo, resultado igual ao de n=9
    assert even_odd_palindrome(10) == (4, 5)


def test_c7_r1():
    # [R1/fronteira] n=11: inclui 11 (ímpar palíndromo) -> (4, 6)
    assert even_odd_palindrome(11) == (4, 6)


def test_c8_r1():
    # [R1/normal] n=6: palíndromos 1..6 -> 3 pares e 3 ímpares
    assert even_odd_palindrome(6) == (3, 3)


def test_c9_r1():
    # [R1/normal] n=5: palíndromos 1..5 -> 2 pares e 3 ímpares
    assert even_odd_palindrome(5) == (2, 3)


def test_c10_r1():
    # [R1/normal] n=20: palíndromos até 20 são 1..9 e 11 -> (4, 6), 22 fica fora
    assert even_odd_palindrome(20) == (4, 6)


def test_c11_r1():
    # [R1/normal] n=22: inclui 22 (par palíndromo) -> (5, 6)
    assert even_odd_palindrome(22) == (5, 6)


def test_c12_r1():
    # [R1/normal] n=33: inclui 22 e 33 -> pares=5, ímpares=7 (1..9, 11, 33)
    assert even_odd_palindrome(33) == (5, 7)


def test_c13_r1():
    # [R1/normal] n=100: palíndromos de 1 a 99: 1-9, 11,22,...,99 -> pares 4+4=8? verificar: 1-digit pares 2,4,6,8 (4); 2-digit pares 22,44,66,88 (4); ímpares 1,3,5,7,9 (5) + 11,33,55,77,99 (5) -> (8, 10)
    assert even_odd_palindrome(100) == (8, 10)


def test_c14_r1():
    # [R1/fronteira] Limite superior n=1000: palíndromos até 1000 (inclui 999 e não 1000) -> (8, 10)+ pares/ímpares de 3 dígitos
    assert even_odd_palindrome(1000) == (16, 26)


def test_c15_r1():
    # [R1/fronteira] n=999 deve excluir 1000 (não palíndromo) e incluir 999 -> mesmo resultado de n=1000
    assert even_odd_palindrome(999) == (16, 26)


def test_c16_r1():
    # [R1/normal] n=101: inclui 101 (ímpar palíndromo) em relação a n=100
    assert even_odd_palindrome(101) == (8, 11)


def test_c17_r1():
    # [R1/normal] n=50: palíndromos até 50 -> 1-9, 11,22,33,44 -> pares 4+2=6? 2-dig pares 22,44 (2); total pares 4+2=6, ímpares 5+ (11,33)=7
    assert even_odd_palindrome(50) == (6, 7)


def test_c18_r1():
    # [R1/normal] n=4: palíndromos 1..4 -> 2 pares, 2 ímpares
    assert even_odd_palindrome(4) == (2, 2)


def test_c19_r1():
    # [R1/normal] n=7: palíndromos 1..7 -> 3 pares, 4 ímpares
    assert even_odd_palindrome(7) == (3, 4)


def test_c20_r1():
    # [R1/normal] n=3: exemplo simples -> (1, 2)
    assert even_odd_palindrome(3) == (1, 2)


def test_c21_r1():
    # [R1/normal] Tipo de retorno deve ser tupla (par, ímpar), não lista
    assert even_odd_palindrome(12) == (4, 6)


def test_c22_r1():
    # [R1/invalida] n=0 está fora do intervalo 1 <= n <= 10^3
    with pytest.raises(ValueError):
        even_odd_palindrome(0)


def test_c23_r1():
    # [R1/invalida] n negativo está fora do intervalo permitido
    with pytest.raises(ValueError):
        even_odd_palindrome(-5)


def test_c24_r1():
    # [R1/invalida] n=1001 está acima do limite superior 10^3
    with pytest.raises(ValueError):
        even_odd_palindrome(1001)
