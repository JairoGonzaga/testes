import pytest
from alvo import modp


# R1 — Retorna 2^n mod p (exemplos da docstring)

def test_r1_exemplo_3_5():
    # 2^3 = 8; 8 mod 5 = 3
    assert modp(3, 5) == 3


def test_r1_exemplo_1101_101():
    # Expoente grande: resultado deve ser 2^1101 mod 101 = 2
    assert modp(1101, 101) == 2


def test_r1_exemplo_0_101():
    # 2^0 = 1; 1 mod 101 = 1 (fronteira n = 0)
    assert modp(0, 101) == 1


def test_r1_exemplo_3_11():
    # 2^3 = 8; 8 mod 11 = 8
    assert modp(3, 11) == 8


def test_r1_exemplo_100_101():
    # 2^100 mod 101 = 1 (pequeno teorema de Fermat, 101 primo)
    assert modp(100, 101) == 1


# R1 — Casos de fronteira derivados da definição 2^n mod p

def test_r1_n_zero_qualquer_p():
    # Qualquer potência de expoente zero é 1; 1 mod p = 1 para p > 1
    assert modp(0, 7) == 1
    assert modp(0, 2) == 1


def test_r1_n_um_resultado_igual_a_2_mod_p():
    # 2^1 = 2; 2 mod p = 2 para p > 2
    assert modp(1, 5) == 2


def test_r1_resultado_sempre_menor_que_p():
    # Como resultado é módulo p, deve estar em [0, p-1]
    for n in range(0, 20):
        for p in (3, 5, 7, 11, 13):
            r = modp(n, p)
            assert 0 <= r < p


def test_r1_resultado_igual_a_potencia_direta_para_valores_pequenos():
    # Comparação com cálculo direto para valores pequenos
    for n in range(0, 15):
        for p in (3, 5, 7, 11, 13, 17):
            assert modp(n, p) == (2 ** n) % p
