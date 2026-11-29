import pytest
from alvo import even_odd_palindrome


# R1 — Exemplos da docstring

def test_r1_exemplo_1_n_3():
    # Palíndromos: 1, 2, 3 -> pares: 1 (o 2), ímpares: 2 (1 e 3)
    assert even_odd_palindrome(3) == (1, 2)


def test_r1_exemplo_2_n_12():
    # Palíndromos: 1..9, 11 -> pares: 2,4,6,8 (4); ímpares: 1,3,5,7,9,11 (6)
    assert even_odd_palindrome(12) == (4, 6)


# R1 — Valores-limite (1 <= n <= 10^3)

def test_r1_limite_inferior_n_1():
    # Único palíndromo no intervalo: 1 (ímpar)
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_limite_inferior_n_2():
    # Palíndromos: 1, 2 -> pares: 1; ímpares: 1
    assert even_odd_palindrome(2) == (1, 1)


def test_r1_limite_superior_n_1000():
    # Palíndromos em [1, 1000]: 1..9 (9), 11..99 (9 pares de dois dígitos de
    # forma ab com a=b: 9), 101..999 (90), e 1000 não é palíndromo.
    # Pares: 2,4,6,8 (4) + 22,44,66,88 (4) + três dígitos com último dígito par
    # e primeiro igual: 4 * 10 * 5 = ... verificado por contagem direta:
    pares = 0
    impares = 0
    for i in range(1, 1001):
        s = str(i)
        if s == s[::-1]:
            if i % 2 == 0:
                pares += 1
            else:
                impares += 1
    assert even_odd_palindrome(1000) == (pares, impares)


def test_r1_limite_superior_resultado_total_1000():
    # Consistência: a soma de pares e ímpares deve ser a quantidade de palíndromos
    pares, impares = even_odd_palindrome(1000)
    total = sum(1 for i in range(1, 1001) if str(i) == str(i)[::-1])
    assert pares + impares == total


# R1 — Intervalo inclusivo: n é incluído quando é palíndromo

def test_r1_inclui_n_quando_palindromo():
    # n = 5 é palíndromo e ímpar: deve ser contado
    assert even_odd_palindrome(5) == (2, 3)


def test_r1_inclui_n_par_quando_palindromo():
    # n = 8 é palíndromo e par: deve ser contado
    assert even_odd_palindrome(8) == (4, 4)


def test_r1_nao_inclui_n_quando_nao_palindromo():
    # n = 10 não é palíndromo: palíndromos em [1,10] são 1..9 -> pares 4, ímpares 5
    assert even_odd_palindrome(10) == (4, 5)


# R1 — Tipo do retorno

def test_r1_retorna_tupla_de_inteiros():
    resultado = even_odd_palindrome(12)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert all(isinstance(x, int) for x in resultado)
