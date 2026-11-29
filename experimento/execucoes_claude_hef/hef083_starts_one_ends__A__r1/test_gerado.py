import pytest
from alvo import starts_one_ends


# R1 — Para n inteiro positivo, retorna a quantidade de inteiros positivos
# com n dígitos que começam OU terminam com 1.
#
# Derivação da fórmula (para n >= 2):
#   - Começam com 1: 10^(n-1) números.
#   - Terminam com 1: 9 * 10^(n-2) números (primeiro dígito 1-9, último fixo em 1,
#     dígitos intermediários livres).
#   - Começam E terminam com 1: 10^(n-2) números.
#   - Total = 10^(n-1) + 9*10^(n-2) - 10^(n-2) = 10^(n-1) + 8*10^(n-2)
#
# Para n = 1: o único número de 1 dígito que começa ou termina com 1 é o próprio 1,
# logo o resultado é 1.


def test_r1_n1_retorna_1():
    # Valor-limite inferior: único número de 1 dígito começando/terminando com 1 é "1"
    assert starts_one_ends(1) == 1


def test_r1_n2_valor_conhecido():
    # Começam com 1: 10..19 (10). Terminam com 1: 11,21,...,91 (9).
    # Ambos: 11 (1). Total = 10 + 9 - 1 = 18.
    assert starts_one_ends(2) == 18


def test_r1_n3_valor_conhecido():
    # 10^2 + 8*10^1 = 100 + 80 = 180
    assert starts_one_ends(3) == 180


def test_r1_n4_valor_conhecido():
    # 10^3 + 8*10^2 = 1000 + 800 = 1800
    assert starts_one_ends(4) == 1800


def test_r1_crescimento_consistente_com_formula():
    # Para n >= 2 o resultado segue 10^(n-1) + 8*10^(n-2)
    for n in range(2, 8):
        esperado = 10 ** (n - 1) + 8 * 10 ** (n - 2)
        assert starts_one_ends(n) == esperado


def test_r1_retorno_e_inteiro():
    assert isinstance(starts_one_ends(3), int)
