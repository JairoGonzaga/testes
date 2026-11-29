import pytest

from alvo import largest_prime_factor


# R1 — Retorna o maior fator primo de n (n > 1, n não primo).

def test_r1_exemplo_docstring_13195():
    # Exemplo da docstring: 13195 = 5 * 7 * 13 * 29
    assert largest_prime_factor(13195) == 29


def test_r1_exemplo_docstring_2048():
    # Exemplo da docstring: 2048 = 2^11
    assert largest_prime_factor(2048) == 2


def test_r1_composto_de_dois_primos_distintos():
    # 6 = 2 * 3 -> maior fator primo é 3
    assert largest_prime_factor(6) == 3


def test_r1_menor_composto_possivel():
    # Menor número composto (não primo e > 1) é 4 = 2 * 2
    assert largest_prime_factor(4) == 2


def test_r1_potencia_de_primo_impar():
    # 27 = 3^3 -> maior fator primo é 3
    assert largest_prime_factor(27) == 3


def test_r1_fator_primo_maior_no_final():
    # 91 = 7 * 13 -> maior fator primo é 13
    assert largest_prime_factor(91) == 13


def test_r1_produto_de_tres_primos_com_repeticao():
    # 360 = 2^3 * 3^2 * 5 -> maior fator primo é 5
    assert largest_prime_factor(360) == 5


def test_r1_quadrado_de_primo_grande():
    # 9409 = 97^2 -> maior fator primo é 97
    assert largest_prime_factor(9409) == 97


def test_r1_resultado_independe_da_ordem_dos_fatores_pequenos():
    # 2 * 3 * 1009 -> maior fator primo é 1009
    assert largest_prime_factor(2 * 3 * 1009) == 1009


def test_r1_resultado_e_primo():
    # Para qualquer entrada válida, o retorno deve ser um número primo
    # que divide n. Verificação por divisão exata.
    n = 13195
    p = largest_prime_factor(n)
    assert n % p == 0
    assert p > 1
    assert all(p % d != 0 for d in range(2, int(p ** 0.5) + 1))
