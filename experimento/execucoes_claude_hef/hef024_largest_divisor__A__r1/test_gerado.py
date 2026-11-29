import pytest

from alvo import largest_divisor


# R1 — Para um número n, retornar o maior número que divide n exatamente,
# sendo esse divisor menor que n.

def test_r1_exemplo_da_docstring_15_retorna_5():
    # Caso citado na docstring: divisores próprios de 15 são 1, 3 e 5; o maior é 5.
    assert largest_divisor(15) == 5


def test_r1_numero_primo_retorna_1():
    # Para primos, o único divisor próprio é 1.
    assert largest_divisor(7) == 1


def test_r1_numero_composto_par_retorna_metade():
    # Para 10, divisores próprios são 1, 2 e 5; o maior é 5 (metade de 10).
    assert largest_divisor(10) == 5


def test_r1_quadrado_perfeito():
    # Para 9, divisores próprios são 1 e 3; o maior é 3.
    assert largest_divisor(9) == 3


def test_r1_resultado_e_sempre_menor_que_n():
    # Verifica a condição "menor que n" para vários valores.
    for n in range(2, 50):
        assert largest_divisor(n) < n


def test_r1_resultado_divide_n_exatamente():
    # O resultado deve dividir n sem resto.
    for n in range(2, 50):
        assert n % largest_divisor(n) == 0


def test_r1_resultado_e_o_maior_divisor_proprio():
    # Confere, por força bruta, que nenhum divisor próprio maior existe.
    for n in range(2, 50):
        esperado = max(d for d in range(1, n) if n % d == 0)
        assert largest_divisor(n) == esperado


def test_r1_fronteira_n_igual_2_retorna_1():
    # Menor valor de n com divisor próprio (1); o único divisor próprio de 2 é 1.
    assert largest_divisor(2) == 1


def test_r1_fronteira_n_igual_3_retorna_1():
    # 3 é primo; o único divisor próprio é 1.
    assert largest_divisor(3) == 1
