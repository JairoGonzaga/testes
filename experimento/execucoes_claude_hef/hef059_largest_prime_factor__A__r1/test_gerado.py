import pytest

from alvo import largest_prime_factor


# R1 — Retorna o maior fator primo de n (assumindo n > 1 e n não primo).

def test_r1_exemplo_docstring_13195():
    # Exemplo da docstring: 13195 = 5 * 7 * 13 * 29
    assert largest_prime_factor(13195) == 29


def test_r1_exemplo_docstring_2048():
    # Exemplo da docstring: 2048 = 2^11
    assert largest_prime_factor(2048) == 2


def test_r1_composto_simples_dois_fatores_primos():
    # 6 = 2 * 3 -> maior fator primo é 3
    assert largest_prime_factor(6) == 3


def test_r1_composto_quadrado_de_primo():
    # 9 = 3^2 -> maior fator primo é 3
    assert largest_prime_factor(9) == 3


def test_r1_potencia_de_dois_retorna_dois():
    # 4 = 2^2 -> maior fator primo é 2
    assert largest_prime_factor(4) == 2


def test_r1_menor_composto_positivo():
    # Menor número composto é 4 -> maior fator primo é 2
    assert largest_prime_factor(4) == 2


def test_r1_fator_primo_grande_em_composto_pequeno():
    # 15 = 3 * 5 -> maior fator primo é 5
    assert largest_prime_factor(15) == 5


def test_r1_composto_com_primo_maior_que_raiz():
    # 2 * 3 * 101 = 606 -> maior fator primo é 101 (maior que sqrt(606))
    assert largest_prime_factor(606) == 101


def test_r1_composto_com_muitos_fatores_repetidos():
    # 3^4 * 5^2 = 2025 -> maior fator primo é 5
    assert largest_prime_factor(2025) == 5


def test_r1_resultado_e_primo():
    # Para qualquer entrada válida, o resultado deve ser primo.
    resultado = largest_prime_factor(13195)
    assert resultado > 1
    assert all(resultado % d != 0 for d in range(2, int(resultado ** 0.5) + 1))


def test_r1_resultado_divide_n():
    # O maior fator primo deve dividir n.
    for n in (13195, 2048, 600851475143 // 71 if False else 13195 * 2):
        assert n % largest_prime_factor(n) == 0
