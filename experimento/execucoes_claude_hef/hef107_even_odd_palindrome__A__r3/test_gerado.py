import pytest
from alvo import even_odd_palindrome


# R1 — Exemplos da docstring

def test_r1_exemplo_1_n_3():
    # Palíndromos: 1, 2, 3 -> pares: 1 (2), ímpares: 2 (1, 3)
    assert even_odd_palindrome(3) == (1, 2)


def test_r1_exemplo_2_n_12():
    # Palíndromos: 1..9, 11 -> pares: 2,4,6,8 (4); ímpares: 1,3,5,7,9,11 (6)
    assert even_odd_palindrome(12) == (4, 6)


# R1 — Valores-limite

def test_r1_limite_inferior_n_1():
    # Único palíndromo no intervalo: 1 (ímpar)
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_limite_n_2():
    # Palíndromos: 1, 2 -> pares: 1, ímpares: 1
    assert even_odd_palindrome(2) == (1, 1)


def test_r1_limite_n_9():
    # Palíndromos 1..9 -> pares: 2,4,6,8 (4); ímpares: 1,3,5,7,9 (5)
    assert even_odd_palindrome(9) == (4, 5)


def test_r1_limite_n_10():
    # Palíndromos até 10 inclusive: 1..9 (10 não é palíndromo)
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_limite_n_11_inclui_11():
    # 11 é palíndromo e ímpar -> pares: 4; ímpares: 6
    assert even_odd_palindrome(11) == (4, 6)


def test_r1_limite_superior_n_1000():
    # Deve executar dentro do limite superior permitido (10^3) e retornar uma tupla de inteiros não negativos
    result = even_odd_palindrome(1000)
    assert isinstance(result, tuple)
    assert len(result) == 2
    even, odd = result
    assert isinstance(even, int) and isinstance(odd, int)
    assert even >= 0 and odd >= 0


def test_r1_limite_superior_n_1000_soma_palindromos():
    # Contagem total de palíndromos em [1, 1000]:
    # 1-digit: 9, 2-digit: 9, 3-digit: 90  -> total 108 (1000 não é palíndromo)
    even, odd = even_odd_palindrome(1000)
    assert even + odd == 108


# R1 — Retorno: tupla (pares, ímpares)

def test_r1_retorno_e_tupla_de_dois_elementos():
    result = even_odd_palindrome(12)
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_r1_ordem_pares_depois_impares():
    # Para n=3: primeiro elemento é contagem de pares (1), segundo de ímpares (2)
    even, odd = even_odd_palindrome(3)
    assert even == 1
    assert odd == 2
