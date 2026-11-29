import pytest

from alvo import largest_divisor


# R1 — Para um número n, retorna o maior número que divide n exatamente
# e que é menor que n.

def test_r1_exemplo_da_docstring():
    # Caso da docstring: divisores de 15 menores que 15 são 1, 3, 5 -> maior é 5
    assert largest_divisor(15) == 5


def test_r1_numero_composto_par():
    # Divisores de 8 menores que 8: 1, 2, 4 -> maior é 4
    assert largest_divisor(8) == 4


def test_r1_quadrado_perfeito():
    # Divisores de 9 menores que 9: 1, 3 -> maior é 3
    assert largest_divisor(9) == 3


def test_r1_potencia_de_dois():
    # Divisores de 16 menores que 16: 1, 2, 4, 8 -> maior é 8
    assert largest_divisor(16) == 8


def test_r1_resultado_e_menor_que_n():
    # O resultado deve ser estritamente menor que n
    for n in [2, 3, 10, 15, 100]:
        assert largest_divisor(n) < n


def test_r1_resultado_divide_n_exatamente():
    # O resultado deve dividir n sem resto
    for n in [6, 10, 15, 21, 100]:
        assert n % largest_divisor(n) == 0


def test_r1_menor_entrada_com_divisor_valido():
    # Menor n para o qual existe divisor próprio positivo: n = 2 -> divisor 1
    assert largest_divisor(2) == 1


def test_r1_numero_primo_retorna_um():
    # Para primos, o único divisor próprio é 1
    assert largest_divisor(7) == 1
    assert largest_divisor(13) == 1


def test_r1_numero_grande():
    # 1000 = 2^3 * 5^3; maior divisor próprio é 500
    assert largest_divisor(1000) == 500
