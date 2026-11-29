import pytest

from alvo import largest_prime_factor


# R1 — Retorna o maior fator primo de n (assumindo n > 1 e n não primo).

def test_r1_exemplo_13195_retorna_29():
    # Exemplo da docstring: 13195 = 5 * 7 * 13 * 29
    assert largest_prime_factor(13195) == 29


def test_r1_exemplo_2048_retorna_2():
    # Exemplo da docstring: 2048 = 2 ** 11
    assert largest_prime_factor(2048) == 2


def test_r1_composto_de_dois_primos_distintos_retorna_o_maior():
    # 6 = 2 * 3 -> maior fator primo é 3
    assert largest_prime_factor(6) == 3


def test_r1_potencia_de_primo_retorna_o_proprio_primo():
    # 9 = 3 ** 2 -> maior fator primo é 3
    assert largest_prime_factor(9) == 3


def test_r1_menor_composto_possivel_retorna_2():
    # 4 = 2 ** 2 é o menor número composto (n > 1 e não primo)
    assert largest_prime_factor(4) == 2


def test_r1_fator_primo_maior_que_raiz_quadrada_e_retornado():
    # 2 * 1000003 -> o maior fator primo é 1000003, maior que sqrt(n)
    assert largest_prime_factor(2 * 1000003) == 1000003


def test_r1_multiplos_fatores_repetidos_retorna_o_maior_primo():
    # 360 = 2^3 * 3^2 * 5 -> maior fator primo é 5
    assert largest_prime_factor(360) == 5


def test_r1_resultado_é_sempre_primo_e_divide_n():
    # Propriedade: o resultado deve ser primo e divisor de n
    n = 600851475143  # 71 * 839 * 1471 * 6857
    result = largest_prime_factor(n)
    assert n % result == 0
    assert result == 6857
