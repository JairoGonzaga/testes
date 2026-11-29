import pytest
from alvo import digits


# R1 — Retorna o produto dos dígitos ímpares de n.
# R1 — Retorna 0 se todos os dígitos forem pares.

def test_r1_exemplo_um_digito_impar():
    # Exemplo da docstring: digits(1) == 1
    assert digits(1) == 1


def test_r1_exemplo_um_digito_par_retorna_zero():
    # Exemplo da docstring: digits(4) == 0
    assert digits(4) == 0


def test_r1_exemplo_produto_dos_impares():
    # Exemplo da docstring: digits(235) == 15  (3 * 5; o 2 é par e é ignorado)
    assert digits(235) == 15


def test_r1_todos_impares_produto_completo():
    # Todos os dígitos ímpares: 1 * 3 * 5 * 7 * 9 = 945
    assert digits(13579) == 945


def test_r1_apenas_pares_retorna_zero():
    # Todos os dígitos pares, com mais de um dígito
    assert digits(2468) == 0


def test_r1_misto_pares_e_impares_com_um_impar():
    # Apenas um dígito ímpar (3) entre pares: produto = 3
    assert digits(286) == 0  # controle: nenhum ímpar -> 0
    assert digits(283) == 3  # um ímpar (3) entre pares


def test_r1_repetidos_ignorando_pares():
    # 3, 3, 5 ímpares -> 3 * 3 * 5 = 45; pares ignorados
    assert digits(3352) == 45


def test_r1_zero_e_par_resulta_em_zero():
    # Zero é dígito par; sem ímpares, o resultado é 0
    assert digits(10) == 1  # 1 é ímpar -> produto = 1
    assert digits(20) == 0  # 2 e 0 são pares -> 0


def test_r1_digitos_ao_redor_do_limite_impar_um():
    # Valor-limite inferior do menor ímpar (1) isolado
    assert digits(11) == 1  # 1 * 1


def test_r1_digito_nove_ímpar_maximo():
    # Valor-limite superior de dígito ímpar (9) isolado
    assert digits(9) == 9


def test_r1_numero_grande_com_pares_e_impares():
    # 1 2 3 4 5 6 7 8 9 -> ímpares 1*3*5*7*9 = 945
    assert digits(123456789) == 945
