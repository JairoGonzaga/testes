import pytest
from alvo import starts_one_ends


# R1 — Para inteiros positivos n, retornar a quantidade de números de n dígitos
# (positivos) que começam ou terminam com 1.

def test_r1_n_1_apenas_o_numero_1():
    # Com 1 dígito, só o próprio 1 começa e termina com 1.
    assert starts_one_ends(1) == 1


def test_r1_n_2_contagem_inicio_ou_fim_com_1():
    # Começam com 1: 10..19 -> 10 números.
    # Terminam com 1: 11,21,...,91 -> 9 números.
    # Interseção (começam e terminam com 1): só o 11 -> 1.
    # Total: 10 + 9 - 1 = 18.
    assert starts_one_ends(2) == 18


def test_r1_n_3_contagem_inicio_ou_fim_com_1():
    # Começam com 1: 100 números (100..199).
    # Terminam com 1: 9 * 10 = 90 números.
    # Começam e terminam com 1: 1 * 10 * 1 = 10 números.
    # Total: 100 + 90 - 10 = 180.
    assert starts_one_ends(3) == 180


def test_r1_n_4_contagem_inicio_ou_fim_com_1():
    # Começam com 1: 10^3 = 1000.
    # Terminam com 1: 9 * 10^2 * 1 = 900.
    # Começam e terminam com 1: 1 * 10^2 * 1 = 100.
    # Total: 1000 + 900 - 100 = 1800.
    assert starts_one_ends(4) == 1800


def test_r1_formula_geral_para_n_maior_que_1():
    # Fórmula: começam com 1 = 10^(n-1); terminam com 1 = 9 * 10^(n-2);
    # ambos = 10^(n-2). Total = 10^(n-1) + 9*10^(n-2) - 10^(n-2) = 18 * 10^(n-2).
    for n in range(2, 8):
        assert starts_one_ends(n) == 18 * 10 ** (n - 2)
</br>
