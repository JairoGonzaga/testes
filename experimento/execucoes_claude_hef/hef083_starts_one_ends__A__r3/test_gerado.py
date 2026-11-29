import pytest
from alvo import starts_one_ends


# R1 — Para inteiro positivo n, retorna a quantidade de inteiros positivos
# de n dígitos que começam OU terminam com 1.
#
# Derivação:
#   - Começam com 1: 10^(n-1) números (primeiro dígito fixo em 1, demais livres).
#   - Terminam com 1: 9 * 10^(n-2) números para n >= 2
#     (primeiro dígito de 1 a 9, dígitos do meio livres, último dígito fixo em 1).
#   - Começam e terminam com 1: 10^(n-2) números para n >= 2.
#   - Total para n >= 2: 10^(n-1) + 9*10^(n-2) - 10^(n-2) = 2 * 10^(n-1) - 10^(n-2).
#   - Para n = 1: apenas o número 1 satisfaz (começa e termina com 1) -> resultado 1.


def test_r1_n1_retorna_1():
    # n = 1: único número de 1 dígito que começa/termina com 1 é o próprio 1
    assert starts_one_ends(1) == 1


def test_r1_n2_retorna_19():
    # n = 2: começam com 1 -> 10..19 (10 números);
    # terminam com 1 -> 11,21,31,41,51,61,71,81,91 (9 números);
    # interseção: 11 (1 número). Total = 10 + 9 - 1 = 18
    assert starts_one_ends(2) == 18


def test_r1_n3_formula():
    # Para n = 3: 2*10^2 - 10^1 = 200 - 10 = 190
    assert starts_one_ends(3) == 190


def test_r1_n4_formula():
    # Para n = 4: 2*10^3 - 10^2 = 2000 - 100 = 1900
    assert starts_one_ends(4) == 1900


def test_r1_n5_formula():
    # Para n = 5: 2*10^4 - 10^3 = 20000 - 1000 = 19000
    assert starts_one_ends(5) == 19000


@pytest.mark.parametrize("n", [2, 3, 4, 5, 6])
def test_r1_formula_geral_para_n_maior_ou_igual_a_2(n):
    # Fórmula geral derivada da regra: 2*10^(n-1) - 10^(n-2)
    esperado = 2 * 10 ** (n - 1) - 10 ** (n - 2)
    assert starts_one_ends(n) == esperado
