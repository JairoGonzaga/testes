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
    # Palíndromos: 1, 2 -> pares: 1 (2), ímpares: 1 (1)
    assert even_odd_palindrome(2) == (1, 1)


def test_r1_limite_n_9():
    # Palíndromos 1..9 -> pares: 2,4,6,8 (4); ímpares: 1,3,5,7,9 (5)
    assert even_odd_palindrome(9) == (4, 5)


def test_r1_limite_n_10():
    # Palíndromos 1..9 (10 não é palíndromo) -> pares 4, ímpares 5
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_limite_n_11():
    # Inclui 11 (ímpar) -> pares 4, ímpares 6
    assert even_odd_palindrome(11) == (4, 6)


def test_r1_limite_superior_n_1000():
    # Limite superior da especificação (1 <= n <= 10^3) deve ser aceito
    result = even_odd_palindrome(1000)
    assert isinstance(result, tuple)
    assert len(result) == 2


# R1 — Propriedades do resultado

def test_r1_retorna_tupla_de_dois_inteiros():
    result = even_odd_palindrome(12)
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert all(isinstance(x, int) for x in result)


def test_r1_soma_igual_quantidade_de_palindromos_n_12():
    # Total de palíndromos em [1, 12] é 10 (1..9 e 11)
    pares, impares = even_odd_palindrome(12)
    assert pares + impares == 10


def test_r1_palindromos_nao_negativos():
    pares, impares = even_odd_palindrome(50)
    assert pares >= 0
    assert impares >= 0
